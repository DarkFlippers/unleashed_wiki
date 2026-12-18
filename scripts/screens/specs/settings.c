/* Settings screens: applications/settings */
#include "screen.h"
#include <gui/modules/submenu.h>
#include <power_settings_app/views/battery_info.h>

SCREEN(settings_battery_info,
       .file = "settings/battery_info",
       .section = "settings",
       .title = "Battery Info",
       .menu_path = "Settings → Power → Battery Info",
       .scene = "applications/settings/power_settings_app/views/battery_info.c") {
    BatteryInfo* bi = battery_info_alloc();
    BatteryInfoModel m = {
        .vbus_voltage = 0.0f,
        .gauge_voltage = 4.15f,
        .gauge_current = -0.0185f,
        .gauge_temperature = 29.0f,
        .charge_voltage_limit = 4.2f,
        .charge = 100,
        .health = 100,
    };
    battery_info_set_data(bi, &m);
    screen_draw_view(canvas, battery_info_get_view(bi));
}

#include <gui/modules/variable_item_list.h>
#include "spec_util.h"

SCREEN(settings_menu,
       .file = "settings/menu",
       .section = "settings",
       .title = "Settings menu",
       .menu_path = "Settings",
       .scene = "applications/services/loader/loader_menu.c") {
    /* loader_menu_build_submenu(): EXTSETTINGS apps, then SETTINGS apps,
     * each sorted by their application.fam order */
    Submenu* submenu = submenu_alloc();
    spec_submenu_items(
        submenu,
        "About",
        "Bluetooth",
        "Clock & Alarm",
        "Desktop",
        "Expansion Modules",
        "Input",
        "LCD and Notifications",
        "Main Menu",
        "Passport",
        "Power",
        "Storage",
        "System",
        NULL);
    screen_draw_view(canvas, submenu_get_view(submenu));
}

SCREEN(settings_power,
       .file = "settings/power",
       .section = "settings",
       .title = "Power settings",
       .menu_path = "Settings → Power",
       .scene = "applications/settings/power_settings_app/scenes/power_settings_scene_start.c") {
    VariableItemList* list = variable_item_list_alloc();
    variable_item_list_add(list, "Battery Info", 1, NULL, NULL);
    variable_item_list_add(list, "Reboot", 1, NULL, NULL);
    variable_item_list_add(list, "Power OFF", 1, NULL, NULL);
    spec_var_item(list, "Auto PowerOff", 8, 0, "OFF");
    spec_var_item(list, "Limit Charge", 6, 0, "OFF");
    screen_draw_view(canvas, variable_item_list_get_view(list));
}

SCREEN(settings_system,
       .file = "settings/system",
       .section = "settings",
       .title = "System settings",
       .menu_path = "Settings → System",
       .scene = "applications/settings/system/system_settings.c") {
    /* system_settings_alloc() with factory defaults */
    VariableItemList* list = variable_item_list_alloc();
    spec_var_item(list, "Hand Orient", 2, 0, "Righty");
    spec_var_item(list, "Units", 2, 0, "Metric");
    spec_var_item(list, "Time Format", 2, 0, "24h");
    spec_var_item(list, "Date Format", 3, 0, "D/M/Y");
    spec_var_item(list, "Log Level", 7, 0, "Default");
    spec_var_item(list, "Log Device", 3, 0, "USART");
    spec_var_item(list, "Log Baud Rate", 8, 4, "230400");
    spec_var_item(list, "Debug", 2, 0, "OFF");
    spec_var_item(list, "Heap Trace", 2, 0, "None");
    spec_var_item(list, "Sleep Method", 2, 0, "Default");
    spec_var_item(list, "File Naming", 2, 0, "Default");
    screen_draw_view(canvas, variable_item_list_get_view(list));
}

/* ---- Passport ---------------------------------------------------------
 * passport.c keeps its render callback private, so the app source is
 * compiled into this spec (as specs/subghz.c does for the frequency
 * analyzer) and drawn on GuiLayerFullscreen, the way passport_app() does. */
#include <dolphin/dolphin.h>
#include <dolphin_passport/passport.c>

SCREEN(settings_passport,
       .file = "settings/passport",
       .section = "settings",
       .title = "Passport",
       .menu_path = "Settings → Passport",
       .scene = "applications/settings/dolphin_passport/passport.c") {
    /* dolphin_stats(): a placeholder dolphin, level 2 with no butthurt
     * (LEVEL2_THRESHOLD..LEVEL3_THRESHOLD = 301..1800 in dolphin_state.c) */
    DolphinStats stats = {
        .icounter = 900,
        .butthurt = 0,
        .timestamp = 0,
        .level = 2,
        .level_up_is_pending = false,
    };
    screen_draw_fullscreen(canvas, render_callback, &stats);
}

/* ---- Power off --------------------------------------------------------- */
#include <gui/modules/dialog_ex.h>

SCREEN(settings_power_off,
       .file = "settings/power_off",
       .section = "settings",
       .title = "Power off confirmation",
       .menu_path = "Settings → Power → Power OFF (or hold BACK on the desktop)",
       .scene = "applications/settings/power_settings_app/scenes/power_settings_scene_power_off.c") {
    /* power_settings_scene_power_off_on_enter(), happy_mode off */
    DialogEx* dialog = dialog_ex_alloc();
    dialog_ex_set_header(dialog, "Turn Off Device?", 64, 0, AlignCenter, AlignTop);
    dialog_ex_set_text(dialog, "   I will be\nwaiting for\n you here...", 78, 14, AlignLeft, AlignTop);
    dialog_ex_set_icon(dialog, 24, 10, &I_dolph_cry_49x54);
    dialog_ex_set_left_button_text(dialog, "Battery");
    dialog_ex_set_right_button_text(dialog, "Power Off");
    screen_draw_view(canvas, dialog_ex_get_view(dialog));
}

/* ---- Main Menu settings ------------------------------------------------
 * Drawing code matches applications/settings/main_menu_settings/main_menu_settings_app.c
 * (commit 8c3584fae, with Reset to default and filled-cube checkboxes). */
#include <gui/elements.h>

typedef enum {
    MmsKindStyle,
    MmsKindIconMode,
    MmsKindReset,
    MmsKindAddExternal,
    MmsKindBuiltin,
    MmsKindExternal,
} MmsKind;

typedef struct {
    MmsKind kind;
    const char* name;
    const Icon* icon;
    bool hidden;
    bool locked;
    bool missing;
} MmsItem;

static void mms_draw_frame(Canvas* canvas, uint8_t y, bool scrollbar, bool moving) {
    const uint8_t x_offset = moving ? 5 : 0;
    const uint8_t width = (scrollbar ? 122 : 127) - x_offset;
    canvas_set_color(canvas, ColorBlack);
    canvas_draw_box(canvas, x_offset, y, width, 12);
    canvas_set_color(canvas, ColorWhite);
    canvas_draw_dot(canvas, x_offset, y);
    canvas_draw_dot(canvas, x_offset + 1, y);
    canvas_draw_dot(canvas, x_offset, y + 1);
    canvas_draw_dot(canvas, x_offset, y + 11);
    canvas_draw_dot(canvas, scrollbar ? 121 : 126, y);
    canvas_draw_dot(canvas, scrollbar ? 121 : 126, y + 11);
}

static void mms_draw_pill(Canvas* canvas, uint8_t x, uint8_t width) {
    canvas_set_color(canvas, ColorWhite);
    canvas_draw_box(canvas, x, 0, width - 1, 13);
    canvas_set_color(canvas, ColorBlack);
    canvas_draw_rframe(canvas, x, 0, width, 13, 1);
    canvas_draw_line(canvas, x + width - 2, 1, x + width - 2, 11);
    canvas_draw_line(canvas, x + 1, 11, x + width - 2, 11);
    canvas_set_color(canvas, ColorWhite);
    canvas_draw_dot(canvas, x + width - 1, 0);
    canvas_set_color(canvas, ColorBlack);
}

static void mms_draw_value(
    Canvas* canvas,
    uint8_t right_edge,
    uint8_t icon_y,
    uint8_t text_y,
    const char* value) {
    const uint8_t value_w = canvas_string_width(canvas, value);
    canvas_draw_icon(canvas, right_edge - 3, icon_y + 2, &I_ButtonRightSmall_3x5);
    canvas_draw_str_aligned(canvas, right_edge - 5, text_y, AlignRight, AlignBottom, value);
    canvas_draw_icon(canvas, right_edge - 10 - value_w, icon_y + 2, &I_ButtonLeftSmall_3x5);
}

static void mms_render(
    Canvas* canvas,
    const MmsItem* items,
    size_t count,
    size_t item_idx,
    size_t list_offset,
    const char* style_name,
    const char* icon_mode_name) {
    const size_t add_row_idx = 3;
    const size_t first_app_idx = 4;
    canvas_clear(canvas);
    canvas_set_font(canvas, FontSecondary);
    canvas_draw_icon(canvas, 0, 0, &I_Background_128x11);

    mms_draw_pill(canvas, 0, 57);
    canvas_draw_str_aligned(canvas, 28, 9, AlignCenter, AlignBottom, "Main Menu");

    const MmsItem* selected = &items[item_idx];
    if(selected->kind == MmsKindStyle || selected->kind == MmsKindIconMode) {
        mms_draw_pill(canvas, 107, 21);
        canvas_draw_icon(canvas, 111, 2, &I_ButtonLeft_4x7);
        canvas_draw_icon(canvas, 119, 2, &I_ButtonRight_4x7);
    } else {
        const char* hint = "Hold:Hide";
        if(selected->kind == MmsKindReset) hint = "Hold:Reset";
        else if(selected->kind == MmsKindAddExternal) hint = "OK:Add";
        else if(selected->kind == MmsKindExternal) hint = "Hold:Del";
        else if(selected->locked) hint = "OK:Move";
        else if(selected->hidden) hint = "Hold:Show";
        const uint8_t hint_w = canvas_string_width(canvas, hint) + 8;
        mms_draw_pill(canvas, 128 - hint_w, hint_w);
        canvas_draw_str_aligned(
            canvas, 128 - hint_w + (hint_w - 1) / 2, 9, AlignCenter, AlignBottom, hint);
    }

    const bool scrollbar = count > 4;
    const bool has_sep = list_offset < add_row_idx;
    const uint8_t right_edge = scrollbar ? 120 : 125;

    for(size_t i = 0; i < 4 && list_offset + i < count; i++) {
        const size_t idx = list_offset + i;
        const MmsItem* item = &items[idx];
        const bool is_sel = (idx == item_idx);
        const uint8_t row_y = 14 + i * 12 + (has_sep ? (idx >= add_row_idx ? 2 : 0) : 1);
        const uint8_t icon_y = row_y + 1;
        const uint8_t text_y = row_y + 9;
        const uint8_t x = 2;

        if(has_sep && idx == add_row_idx) {
            canvas_set_color(canvas, ColorBlack);
            for(uint8_t sx = 2; sx <= right_edge; sx += 2) {
                canvas_draw_dot(canvas, sx, row_y - 2);
            }
        }

        if(is_sel) {
            mms_draw_frame(canvas, row_y, scrollbar, false);
        } else {
            canvas_set_color(canvas, ColorBlack);
        }

        if(item->kind == MmsKindStyle) {
            canvas_draw_box(canvas, x + 1, icon_y + 1, 3, 3);
            canvas_draw_box(canvas, x + 6, icon_y + 1, 3, 3);
            canvas_draw_box(canvas, x + 1, icon_y + 6, 3, 3);
            canvas_draw_box(canvas, x + 6, icon_y + 6, 3, 3);
        } else if(item->kind == MmsKindIconMode) {
            canvas_draw_rframe(canvas, x, icon_y, 10, 10, 1);
            canvas_draw_box(canvas, x + 3, icon_y + 3, 4, 4);
        } else if(item->kind == MmsKindAddExternal) {
            canvas_draw_box(canvas, x + 4, icon_y + 1, 2, 8);
            canvas_draw_box(canvas, x + 1, icon_y + 4, 8, 2);
        } else {
            canvas_draw_icon(canvas, x, icon_y, item->icon);
        }

        uint8_t label_x = x + 13;
        if(idx >= first_app_idx) {
            char pos_str[16];
            snprintf(pos_str, sizeof(pos_str), "%zu. ", idx - first_app_idx + 1);
            canvas_draw_str(canvas, label_x, text_y, pos_str);
            label_x += canvas_string_width(canvas, pos_str);
        }

        if(item->kind == MmsKindExternal) {
            canvas_draw_str(canvas, label_x, text_y, item->name);
            canvas_draw_str_aligned(
                canvas, right_edge, text_y, AlignRight, AlignBottom, item->missing ? "N/A" : "EXT");
        } else if(item->kind == MmsKindBuiltin) {
            canvas_draw_str(canvas, label_x, text_y, item->name);
            if(item->locked) {
                canvas_draw_icon(canvas, right_edge - 7, icon_y + 1, &I_Lock_7x8);
            } else {
                canvas_draw_frame(canvas, right_edge - 7, icon_y + 1, 7, 7);
                if(!item->hidden) {
                    canvas_draw_box(canvas, right_edge - 5, icon_y + 3, 3, 3);
                }
            }
        } else if(item->kind == MmsKindReset) {
            canvas_draw_str(canvas, label_x, text_y, item->name);
        } else if(item->kind == MmsKindAddExternal) {
            canvas_draw_str(canvas, label_x, text_y, item->name);
            canvas_draw_icon(canvas, right_edge - 5, icon_y + 1, &I_ButtonRight_4x7);
        } else if(item->kind == MmsKindStyle) {
            canvas_draw_str(canvas, label_x, text_y, item->name);
            mms_draw_value(canvas, right_edge, icon_y, text_y, style_name);
        } else if(item->kind == MmsKindIconMode) {
            canvas_draw_str(canvas, label_x, text_y, item->name);
            mms_draw_value(canvas, right_edge, icon_y, text_y, icon_mode_name);
        }
    }

    if(scrollbar) {
        canvas_set_color(canvas, ColorBlack);
        elements_scrollbar_pos(canvas, 126, 15, 49, item_idx, count);
    }
}

static const MmsItem mms_demo_items[] = {
    {.kind = MmsKindStyle, .name = "Style"},
    {.kind = MmsKindIconMode, .name = "Ext Icon"},
    {.kind = MmsKindReset, .name = "Reset to default", .icon = &I_back_10px},
    {.kind = MmsKindAddExternal, .name = "Add external app"},
    {.kind = MmsKindExternal, .name = "MFKey", .icon = &I_Nfc_10px},
    {.kind = MmsKindBuiltin, .name = "Sub-GHz", .icon = &I_sub1_10px},
    {.kind = MmsKindBuiltin, .name = "125 kHz RFID", .icon = &I_125_10px, .hidden = true},
    {.kind = MmsKindBuiltin, .name = "Settings", .icon = &I_settings_10px, .locked = true},
};

SCREEN(settings_main_menu,
       .file = "settings/main_menu",
       .section = "settings",
       .title = "Main Menu settings (Style, Ext Icon, Reset to default, Add external app)",
       .menu_path = "Settings → Main Menu",
       .scene = "applications/settings/main_menu_settings/main_menu_settings_app.c") {
    static const MmsItem top_items[] = {
        {.kind = MmsKindStyle, .name = "Style"},
        {.kind = MmsKindIconMode, .name = "Ext Icon"},
        {.kind = MmsKindReset, .name = "Reset to default", .icon = &I_back_10px},
        {.kind = MmsKindAddExternal, .name = "Add external app"},
        {.kind = MmsKindBuiltin, .name = "Apps", .icon = &I_Apps_10px},
        {.kind = MmsKindBuiltin, .name = "Sub-GHz", .icon = &I_sub1_10px},
        {.kind = MmsKindBuiltin, .name = "125 kHz RFID", .icon = &I_125_10px},
        {.kind = MmsKindBuiltin, .name = "NFC", .icon = &I_Nfc_10px},
        {.kind = MmsKindBuiltin, .name = "Settings", .icon = &I_settings_10px, .locked = true},
    };
    mms_render(canvas, top_items, sizeof(top_items) / sizeof(top_items[0]), 0, 0, "Default", "Zoom");
}

SCREEN(settings_main_menu_items,
       .file = "settings/main_menu_items",
       .section = "settings",
       .title = "Main Menu settings (pinned app, shown/hidden items, locked Settings)",
       .menu_path = "Settings → Main Menu",
       .scene = "applications/settings/main_menu_settings/main_menu_settings_app.c") {
    mms_render(
        canvas,
        mms_demo_items,
        sizeof(mms_demo_items) / sizeof(mms_demo_items[0]),
        5,
        4,
        "Default",
        "Zoom");
}

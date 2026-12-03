"""Add constants for Workday integration."""

from __future__ import annotations

import logging

from homeassistant.const import WEEKDAYS, Platform

LOGGER = logging.getLogger(__package__)

ALLOWED_DAYS = [*WEEKDAYS, "holiday", "makeup_day"]

DOMAIN = "china_workday"
PLATFORMS = [Platform.SENSOR]

CONF_WORKDAYS = "workdays"
CONF_EXCLUDES = "excludes"
CONF_ADD_HOLIDAYS = "add_holidays"
CONF_REMOVE_HOLIDAYS = "remove_holidays"

# 新增配置项
CONF_ENABLE_WEEK_TYPE = "enable_week_type"
CONF_WEEK_TYPE_START_DATE = "week_type_start_date"
CONF_IMPORTANT_DATES = "important_dates"

# 2026-12 工作日类型预设（老板 12-03 令）
CONF_WORKDAY_TYPE = "workday_type"
CONF_WEEK_TYPE_ANCHOR = "week_type_anchor"
CONF_SHIFT_START_DATE = "shift_start_date"

WORKDAY_TYPE_STANDARD = "standard"        # 法定工作日（双休：周一至周五+调休上班日；休法定节假日及周末）
WORKDAY_TYPE_SINGLE_REST = "single_rest"  # 单休制(仅休周日)
WORKDAY_TYPE_ALTERNATING = "alternating"  # 大小周制
WORKDAY_TYPE_SHIFT = "shift_4_3"          # 轮班制 4天3班
WORKDAY_TYPES = [
    WORKDAY_TYPE_STANDARD,
    WORKDAY_TYPE_SINGLE_REST,
    WORKDAY_TYPE_ALTERNATING,
    WORKDAY_TYPE_SHIFT,
]
WEEK_TYPE_ANCHOR_BIG = "big"    # 大小周制(本周休周六、日)
WEEK_TYPE_ANCHOR_SMALL = "small" # 大小周制(本周休周日)
WEEK_TYPE_ANCHORS = [WEEK_TYPE_ANCHOR_BIG, WEEK_TYPE_ANCHOR_SMALL]

# By default, Monday - Friday are workdays
DEFAULT_WORKDAYS = ["mon", "tue", "wed", "thu", "fri"]
# By default, public holidays, Saturdays and Sundays are excluded from workdays
DEFAULT_EXCLUDES = ["sat", "sun", "holiday"]
DEFAULT_NAME = "牛马日历"

# 传感器唯一ID后缀
SENSOR_WORK_STATUS = "work_status"

# 牛马状态传感器的两个状态
STATE_WORKING = "在做牛马"
STATE_RESTING = "牛马放风"
SENSOR_NEXT_CHINA_HOLIDAY = "next_china_holiday"
SENSOR_NEXT_CHINA_HOLIDAY_START = "next_china_holiday_start"
SENSOR_DAYS_UNTIL_CHINA_HOLIDAY = "days_until_china_holiday"
SENSOR_CHINA_HOLIDAY_DURATION = "china_holiday_duration"
SENSOR_WEEK_TYPE = "week_type"
SENSOR_NEXT_IMPORTANT_DATE = "next_important_date"
SENSOR_NEXT_IMPORTANT_DATE_NAME = "next_important_date_name"
SENSOR_DAYS_UNTIL_IMPORTANT = "days_until_important"
SENSOR_DAYS_UNTIL_NEXT_RESTDAY = "days_until_next_restday"

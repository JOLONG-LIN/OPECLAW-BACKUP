#!/usr/bin/osascript

tell application "Calendar"
    set targetCal to calendar "日本旅行 2026"
    
    tell targetCal
        -- ==================== Day 1 - 5/1 香港→东京 ====================
        make new event with properties {summary:"✈️ HX608 香港→成田", start date:date "2026 年 5 月 1 日 上午 9:10", end date:date "2026 年 5 月 1 日 下午 2:55", description:"香港国际机场→东京成田机场\n⚠️ 提前 2 小时到达", location:"香港国际机场"}
        
        make new event with properties {summary:"🚃 成田机场→市区", start date:date "2026 年 5 月 1 日 下午 4:00", end date:date "2026 年 5 月 1 日 下午 5:30", description:"成田特快 N'EX 或 京成 Skyliner", location:"成田机场"}
        
        make new event with properties {summary:"🏨 酒店入住 (第 1 晚)", start date:date "2026 年 5 月 1 日 下午 6:00", end date:date "2026 年 5 月 1 日 下午 7:00", description:"推荐：新宿格拉斯丽酒店\n新宿站东口步行 3 分钟\n或：涩谷卓越大酒店/上野诺加上酒店", location:"新宿"}
        
        make new event with properties {summary:"🌃 晚间：新宿/涩谷", start date:date "2026 年 5 月 1 日 下午 8:00", end date:date "2026 年 5 月 1 日 下午 10:00", description:"SHIBUYA SKY 观景台（需预约）", location:"新宿/涩谷"}
        
        -- ==================== Day 2 - 5/2 富士山一日游 ====================
        make new event with properties {summary:"🗻 富士山一日游", start date:date "2026 年 5 月 2 日 上午 8:00", end date:date "2026 年 5 月 2 日 下午 6:00", description:"河口湖→忍野八海→山中湖→奥特莱斯\n⚠️ 提前飞猪/淘宝预订", location:"富士山"}
        
        make new event with properties {summary:"🏨 酒店入住 (第 2 晚)", start date:date "2026 年 5 月 2 日 下午 7:00", end date:date "2026 年 5 月 2 日 下午 8:00", description:"续住同一酒店", location:"新宿"}
        
        -- ==================== Day 3 - 5/3 京都一日游 ====================
        make new event with properties {summary:"🚄 东京→京都", start date:date "2026 年 5 月 3 日 上午 8:00", end date:date "2026 年 5 月 3 日 上午 10:30", description:"新干线：东京站→京都站", location:"东京站"}
        
        make new event with properties {summary:"⛩️ 伏见稻荷大社", start date:date "2026 年 5 月 3 日 上午 11:00", end date:date "2026 年 5 月 3 日 中午 12:00", description:"千本鸟居", location:"伏见稻荷大社"}
        
        make new event with properties {summary:"🏯 清水寺 + 二年坂三年坂", start date:date "2026 年 5 月 3 日 中午 12:00", end date:date "2026 年 5 月 3 日 下午 2:00", description:"老街散步", location:"清水寺"}
        
        make new event with properties {summary:"🏛️ 金阁寺", start date:date "2026 年 5 月 3 日 下午 2:00", end date:date "2026 年 5 月 3 日 下午 5:00", description:"京都必去", location:"金阁寺"}
        
        make new event with properties {summary:"🚄 京都→东京", start date:date "2026 年 5 月 3 日 下午 7:00", end date:date "2026 年 5 月 3 日 下午 9:30", description:"新干线返程", location:"京都站"}
        
        make new event with properties {summary:"🏨 酒店入住 (第 3 晚)", start date:date "2026 年 5 月 3 日 下午 10:00", end date:date "2026 年 5 月 3 日 下午 11:00", description:"续住同一酒店", location:"新宿"}
        
        -- ==================== Day 4 - 5/4 东京自由行 ====================
        make new event with properties {summary:"⛩️ 浅草寺 + 雷门", start date:date "2026 年 5 月 4 日 上午 9:00", end date:date "2026 年 5 月 4 日 上午 11:00", description:"仲见世商店街", location:"浅草寺"}
        
        make new event with properties {summary:"🍜 午餐：上野", start date:date "2026 年 5 月 4 日 上午 11:30", end date:date "2026 年 5 月 4 日 中午 12:30", description:"上野拉面街", location:"上野"}
        
        make new event with properties {summary:"🎌 秋叶原/银座", start date:date "2026 年 5 月 4 日 下午 1:00", end date:date "2026 年 5 月 4 日 下午 5:00", description:"动漫/购物", location:"秋叶原/银座"}
        
        make new event with properties {summary:"🛍️ 购物：药妆/电器", start date:date "2026 年 5 月 4 日 下午 5:00", end date:date "2026 年 5 月 4 日 下午 7:00", description:"Sundrug/Bic Camera", location:"银座/新宿"}
        
        make new event with properties {summary:"🏨 酒店入住 (第 4 晚)", start date:date "2026 年 5 月 4 日 下午 7:00", end date:date "2026 年 5 月 4 日 下午 8:00", description:"最后一晚", location:"新宿"}
        
        make new event with properties {summary:"🌃 晚餐：涩谷/新宿", start date:date "2026 年 5 月 4 日 下午 8:00", end date:date "2026 年 5 月 4 日 下午 10:00", description:"最后购物", location:"涩谷/新宿"}
        
        -- ==================== Day 5 - 5/5 返程 ====================
        make new event with properties {summary:"🛍️ 最后购物", start date:date "2026 年 5 月 5 日 上午 9:00", end date:date "2026 年 5 月 5 日 上午 11:00", description:"唐吉诃德", location:"东京"}
        
        make new event with properties {summary:"🏨 酒店退房", start date:date "2026 年 5 月 5 日 上午 11:00", end date:date "2026 年 5 月 5 日 上午 11:30", description:"寄存行李", location:"新宿"}
        
        make new event with properties {summary:"🚃 前往成田机场", start date:date "2026 年 5 月 5 日 上午 11:30", end date:date "2026 年 5 月 5 日 下午 1:00", description:"成田特快 N'EX", location:"成田机场"}
        
        make new event with properties {summary:"✈️ HX605 成田→香港", start date:date "2026 年 5 月 5 日 下午 2:50", end date:date "2026 年 5 月 5 日 下午 6:45", description:"成田机场→香港国际机场", location:"成田机场"}
    end tell
end tell

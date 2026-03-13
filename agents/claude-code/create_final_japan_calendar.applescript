#!/usr/bin/osascript

tell application "Calendar"
    set targetCal to calendar "日本旅行 2026"
    
    tell targetCal
        -- ==================== Day 1 - 5/1 香港→东京 ====================
        make new event with properties {summary:"✈️ 航班：香港→东京 HX608", start date:date "2026年5月1日 上午9:10", end date:date "2026年5月1日 下午2:55", description:"香港国际机场→东京成田机场\n⚠️ 提前 2 小时到达机场", location:"香港国际机场"}
        
        make new event with properties {summary:"🚃 机场→市区", start date:date "2026年5月1日 下午4:00", end date:date "2026年5月1日 下午5:30", description:"成田特快 N'EX 或 京成 Skyliner", location:"成田机场"}
        
        make new event with properties {summary:"🏨 酒店入住", start date:date "2026年5月1日 下午6:00", end date:date "2026年5月1日 下午7:00", description:"建议区域：新宿/涩谷/上野", location:"东京"}
        
        make new event with properties {summary:"🌃 晚间活动：新宿/涩谷", start date:date "2026年5月1日 下午8:00", end date:date "2026年5月1日 下午10:00", description:"购物、餐饮、SHIBUYA SKY 观景台", location:"新宿/涩谷"}
        
        -- ==================== Day 2 - 5/2 富士山一日游 ====================
        make new event with properties {summary:"🗻 富士山一日游", start date:date "2026年5月2日 上午8:00", end date:date "2026年5月2日 下午6:00", description:"河口湖→忍野八海→山中湖→奥特莱斯\n⚠️ 提前飞猪/淘宝预订一日游", location:"富士山"}
        
        -- ==================== Day 3 - 5/3 京都一日游 ====================
        make new event with properties {summary:"🚄 东京→京都", start date:date "2026年5月3日 上午8:00", end date:date "2026年5月3日 上午10:30", description:"新干线：东京站→京都站\n约 2 小时 30 分钟", location:"东京站"}
        
        make new event with properties {summary:"⛩️ 伏见稻荷大社", start date:date "2026年5月3日 上午11:00", end date:date "2026年5月3日 下午1:00", description:"千本鸟居", location:"伏见稻荷大社"}
        
        make new event with properties {summary:"🏯 清水寺 + 二年坂三年坂", start date:date "2026年5月3日 下午2:00", end date:date "2026年5月3日 下午4:00", description:"老街散步", location:"清水寺"}
        
        make new event with properties {summary:"🏛️ 金阁寺", start date:date "2026年5月3日 下午4:30", end date:date "2026年5月3日 下午6:00", description:"京都必去景点", location:"金阁寺"}
        
        make new event with properties {summary:"🚄 京都→东京", start date:date "2026年5月3日 下午8:00", end date:date "2026年5月3日 下午10:30", description:"新干线返程", location:"京都站"}
        
        -- ==================== Day 4 - 5/4 东京自由行 ====================
        make new event with properties {summary:"⛩️ 浅草寺 + 雷门", start date:date "2026年5月4日 上午9:00", end date:date "2026年5月4日 上午11:00", description:"仲见世商店街", location:"浅草寺"}
        
        make new event with properties {summary:"🍜 午餐：上野", start date:date "2026年5月4日 上午11:30", end date:date "2026年5月4日 下午12:30", description:"上野拉面街", location:"上野"}
        
        make new event with properties {summary:"🎌 秋叶原/银座", start date:date "2026年5月4日 下午1:00", end date:date "2026年5月4日 下午5:00", description:"动漫/购物", location:"秋叶原/银座"}
        
        make new event with properties {summary:"🛍️ 购物：药妆/电器", start date:date "2026年5月4日 下午5:00", end date:date "2026年5月4日 下午7:00", description:"Sundrug/Bic Camera", location:"银座/新宿"}
        
        make new event with properties {summary:"🌃 晚餐：涩谷/新宿", start date:date "2026年5月4日 下午8:00", end date:date "2026年5月4日 下午10:00", description:"最后购物", location:"涩谷/新宿"}
        
        -- ==================== Day 5 - 5/5 返程 ====================
        make new event with properties {summary:"🛍️ 最后购物", start date:date "2026年5月5日 上午9:00", end date:date "2026年5月5日 上午11:00", description:"酒店附近购物", location:"东京"}
        
        make new event with properties {summary:"🏨 退房→机场", start date:date "2026年5月5日 上午11:30", end date:date "2026年5月5日 下午1:00", description:"前往成田机场", location:"成田机场"}
        
        make new event with properties {summary:"✈️ 航班：成田→香港 HX605", start date:date "2026年5月5日 下午2:50", end date:date "2026年5月5日 下午6:45", description:"东京成田机场→香港国际机场", location:"成田机场"}
    end tell
end tell

#!/usr/bin/osascript

tell application "Calendar"
    set targetCal to calendar "日本旅行 2026"
    
    tell targetCal
        -- Day 1 - 5/1 香港→东京
        make new event with properties {summary:"✈️ 出发：香港→东京 HX608", start date:date "2026年5月1日 上午9:10", end date:date "2026年5月1日 下午2:55", description:"香港机场→成田机场\n⚠️ 提前 2 小时到机场", location:"香港国际机场"}
        
        make new event with properties {summary:"🏨 东京酒店入住", start date:date "2026年5月1日 下午6:00", end date:date "2026年5月1日 下午7:00", description:"建议区域：新宿/涩谷/上野", location:"东京"}
        
        make new event with properties {summary:"🌃 晚上：新宿/涩谷", start date:date "2026年5月1日 下午8:00", end date:date "2026年5月1日 下午10:00", description:"购物、餐饮、SHIBUYA SKY 观景台", location:"新宿/涩谷"}
        
        -- Day 2 - 5/2 富士山一日游
        make new event with properties {summary:"🗻 富士山一日游", start date:date "2026年5月2日 上午7:30", end date:date "2026年5月2日 下午6:30", description:"河口湖→忍野八海→山中湖→奥特莱斯\n⚠️ 提前飞猪/淘宝预订一日游", location:"富士山"}
        
        -- Day 3 - 5/3 京都一日游
        make new event with properties {summary:"🏙️ 京都一日游", start date:date "2026年5月3日 上午8:00", end date:date "2026年5月3日 下午8:00", description:"伏见稻荷大社→清水寺→金阁寺\n⚠️ 东京站乘新干线（约 2.5 小时）", location:"京都"}
        
        -- Day 4 - 5/4 东京自由行
        make new event with properties {summary:"🗼 东京自由行", start date:date "2026年5月4日 上午9:00", end date:date "2026年5月4日 下午9:00", description:"浅草寺→上野→秋叶原/银座→涩谷\n购物：药妆/电器/伴手礼", location:"东京"}
        
        -- Day 5 - 5/5 返程
        make new event with properties {summary:"🛍️ 最后购物", start date:date "2026年5月5日 上午9:00", end date:date "2026年5月5日 上午11:00", description:"酒店附近最后购物", location:"东京"}
        
        make new event with properties {summary:"✈️ 返程：成田→香港 HX605", start date:date "2026年5月5日 下午2:50", end date:date "2026年5月5日 下午6:45", description:"成田机场→香港机场\n⚠️ 提前 2 小时到机场", location:"成田机场"}
    end tell
end tell

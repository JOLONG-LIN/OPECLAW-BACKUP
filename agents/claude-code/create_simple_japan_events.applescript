#!/usr/bin/osascript

tell application "Calendar"
    set targetCal to calendar "日本旅行 2026"
    
    tell targetCal
        -- Day 1 - 5/1 出发
        make new event with properties {summary:"✈️ 出发：香港→东京 HX608", start date:date "2026年5月1日 上午9:10", end date:date "2026年5月1日 下午2:55", description:"香港机场 T1→成田机场\n⚠️ 提前 2 小时到机场", location:"香港国际机场"}
        
        make new event with properties {summary:"🏨 东京酒店入住（新宿）", start date:date "2026年5月1日 下午6:00", end date:date "2026年5月1日 下午7:00", location:"新宿"}
        
        make new event with properties {summary:"🌃 涩谷 SKY 观景台 ⭐", start date:date "2026年5月1日 下午8:30", end date:date "2026年5月1日 下午10:00", description:"⚠️ 需提前 2 周官网预约", location:"涩谷 SKY"}
        
        -- Day 2 - 5/2 富士山
        make new event with properties {summary:"🗻 富士山一日游", start date:date "2026年5月2日 上午7:30", end date:date "2026年5月2日 下午6:30", description:"07:30 新宿集合\n行程：河口湖→五合目→忍野八海→御殿场 Outlet\n⚠️ 提前飞猪预订", location:"富士山"}
        
        -- Day 3 - 5/3 东京市区
        make new event with properties {summary:"⛩️ 明治神宫 ⭐", start date:date "2026年5月3日 上午8:00", end date:date "2026年5月3日 上午10:00", location:"明治神宫"}
        
        make new event with properties {summary:"🎌 原宿逛街", start date:date "2026年5月3日 上午10:30", end date:date "2026年5月3日 下午12:00", location:"原宿"}
        
        make new event with properties {summary:"⛩️ 浅草寺 ⭐", start date:date "2026年5月3日 下午2:00", end date:date "2026年5月3日 下午4:00", location:"浅草寺"}
        
        -- Day 4 - 5/4 京都
        make new event with properties {summary:"🏙️ 京都一日游", start date:date "2026年5月4日 上午7:00", end date:date "2026年5月4日 下午8:00", description:"07:00 东京站新干线出发\n行程：清水寺→二年坂三年坂→伏见稻荷大社\n20:00 返回东京", location:"京都"}
        
        -- Day 5 - 5/5 返程
        make new event with properties {summary:"🛍️ 最后购物", start date:date "2026年5月5日 上午9:00", end date:date "2026年5月5日 上午11:00", description:"新宿药妆店补货", location:"新宿"}
        
        make new event with properties {summary:"✈️ 返程：成田→香港 HX605", start date:date "2026年5月5日 下午3:50", end date:date "2026年5月5日 下午6:45", description:"成田机场→香港机场 T1\n⚠️ 提前 2 小时到机场（日本时间 13:50 前）", location:"成田机场"}
    end tell
end tell

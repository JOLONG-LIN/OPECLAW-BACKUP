#!/usr/bin/osascript

tell application "Calendar"
    set targetCal to calendar "日本旅行 2026"
    
    -- Day 1 主事件
    tell targetCal
        make new event with properties {summary:"🇯🇵 日本旅行 Day 1 - 香港→东京", start date:date "2026年5月1日", end date:date "2026年5月2日", description:"航班：HX608 香港 09:10→成田 14:55（香港时间）\n抵达后：Suica 卡→新宿酒店→涩谷 SKY 夜景", location:"东京"}
        
        -- 航班事件
        make new event with properties {summary:"✈️ HX608 香港→成田（去程航班）", start date:date "2026年5月1日 上午9:10", end date:date "2026年5月1日 下午2:55", description:"香港国际机场 T1→东京成田机场\n\n⚠️ 提前 2 小时到达机场", location:"香港国际机场"}
        
        -- 其他 Day 1 事件
        make new event with properties {summary:"🚃 成田机场→新宿", start date:date "2026年5月1日 下午4:00", end date:date "2026年5月1日 下午5:00", description:"购买 Suica 卡，搭乘成田特快 N'EX 前往新宿（约 80 分钟）", location:"成田机场"}
        make new event with properties {summary:"🏨 酒店入住（新宿）", start date:date "2026年5月1日 下午6:00", end date:date "2026年5月1日 下午7:00", location:"新宿"}
        make new event with properties {summary:"🍜 晚餐：新宿拉面街", start date:date "2026年5月1日 下午7:00", end date:date "2026年5月1日 下午8:00", description:"推荐：一兰/一风堂或寿司", location:"新宿"}
        make new event with properties {summary:"🌃 涩谷 SKY 观景台 ⭐必去", start date:date "2026年5月1日 下午8:30", end date:date "2026年5月1日 下午10:00", description:"涩谷十字路口夜景\n\n⚠️ 需提前 2 周预约！官网：shibuya-sky.com\n门票约 1800 日元", location:"涩谷 SKY"}
        
        -- Day 2
        make new event with properties {summary:"🗻 富士山一日游", start date:date "2026年5月2日", end date:date "2026年5月3日", description:"07:30 新宿集合\n\n行程：河口湖→富士山五合目→忍野八海→御殿场 Outlet\n18:30 返回新宿", location:"富士山"}
        make new event with properties {summary:"🚌 富士山一日游集合", start date:date "2026年5月2日 上午7:30", end date:date "2026年5月2日 上午8:00", description:"新宿站附近集合（飞猪参团）", location:"新宿"}
        make new event with properties {summary:"🗻 河口湖", start date:date "2026年5月2日 上午9:00", end date:date "2026年5月2日 上午10:00", description:"远眺富士山，拍照打卡", location:"河口湖"}
        make new event with properties {summary:"🗻 富士山五合目", start date:date "2026年5月2日 上午10:30", end date:date "2026年5月2日 上午11:30", description:"海拔 2305 米，近距离感受富士山", location:"富士山五合目"}
        make new event with properties {summary:"💧 忍野八海", start date:date "2026年5月2日 下午12:00", end date:date "2026年5月2日 下午1:00", description:"日本名水百选，传统村落 + 富士山背景", location:"忍野八海"}
        make new event with properties {summary:"🛍️ 御殿场 Outlet", start date:date "2026年5月2日 下午2:30", end date:date "2026年5月2日 下午4:30", description:"购物时间", location:"御殿场"}
        make new event with properties {summary:"🚌 返回新宿", start date:date "2026年5月2日 下午6:30", end date:date "2026年5月2日 下午7:30", description:"新宿解散", location:"新宿"}
        
        -- Day 3
        make new event with properties {summary:"⛩️ 东京市区游", start date:date "2026年5月3日", end date:date "2026年5月4日", description:"明治神宫→原宿→浅草寺", location:"东京"}
        make new event with properties {summary:"⛩️ 明治神宫 ⭐必去", start date:date "2026年5月3日 上午8:00", end date:date "2026年5月3日 上午10:00", description:"参拜、森林步道", location:"明治神宫"}
        make new event with properties {summary:"🎌 原宿逛街", start date:date "2026年5月3日 上午10:30", end date:date "2026年5月3日 下午12:00", description:"竹下通、潮牌店", location:"原宿"}
        make new event with properties {summary:"⛩️ 浅草寺 ⭐必去", start date:date "2026年5月3日 下午2:00", end date:date "2026年5月3日 下午4:00", description:"雷门→仲见世通→本堂参拜", location:"浅草寺"}
        make new event with properties {summary:"🗼 东京晴空塔（可选）", start date:date "2026年5月3日 下午4:00", end date:date "2026年5月3日 下午6:00", description:"登塔观景", location:"晴空塔"}
        
        -- Day 4
        make new event with properties {summary:"🏙️ 京都一日游", start date:date "2026年5月4日", end date:date "2026年5月5日", description:"07:00 东京站新干线出发\n\n行程：清水寺→二年坂三年坂→伏见稻荷大社\n20:00 返回东京", location:"京都"}
        make new event with properties {summary:"🚃 前往东京站", start date:date "2026年5月4日 上午6:30", end date:date "2026年5月4日 上午7:00", description:"JR 山手线前往东京站（约 15 分钟）", location:"东京站"}
        make new event with properties {summary:"🚄 新干线：东京→京都", start date:date "2026年5月4日 上午7:00", end date:date "2026年5月4日 上午7:30", description:"购买指定席票（14200 日元）", location:"东京站"}
        make new event with properties {summary:"⛩️ 清水寺", start date:date "2026年5月4日 上午10:30", end date:date "2026年5月4日 下午12:30", description:"京都站→清水寺（巴士 206 路）", location:"清水寺"}
        make new event with properties {summary:"🍵 午餐：清水寺周边", start date:date "2026年5月4日 下午12:30", end date:date "2026年5月4日 下午1:30", description:"推荐：汤豆腐、抹茶甜品", location:"清水寺周边"}
        make new event with properties {summary:"🏮 二年坂三年坂", start date:date "2026年5月4日 下午1:30", end date:date "2026年5月4日 下午3:00", description:"传统街道拍照", location:"二年坂三年坂"}
        make new event with properties {summary:"⛩️ 伏见稻荷大社", start date:date "2026年5月4日 下午3:00", end date:date "2026年5月4日 下午5:00", description:"千本鸟居打卡", location:"伏见稻荷大社"}
        make new event with properties {summary:"🚄 新干线：京都→东京", start date:date "2026年5月4日 下午5:30", end date:date "2026年5月4日 下午6:00", description:"京都站返程", location:"京都站"}
        
        -- Day 5
        make new event with properties {summary:"✈️ 日本旅行 Day 5 - 返程香港", start date:date "2026年5月5日", end date:date "2026年5月6日", description:"航班：HX605 成田 14:50→香港 18:45（香港时间）\n上午最后购物→前往成田机场", location:"东京→香港"}
        make new event with properties {summary:"💊 最后购物补货", start date:date "2026年5月5日 上午9:00", end date:date "2026年5月5日 上午11:00", description:"新宿药妆店（松本清、大国药妆）", location:"新宿"}
        make new event with properties {summary:"🏨 酒店退房", start date:date "2026年5月5日 上午11:00", end date:date "2026年5月5日 上午11:30", description:"寄存行李", location:"新宿酒店"}
        make new event with properties {summary:"🚃 新宿→成田机场", start date:date "2026年5月5日 上午11:30", end date:date "2026年5月5日 下午1:00", description:"成田特快 N'EX（约 60 分钟）", location:"成田机场"}
        make new event with properties {summary:"✈️ HX605 成田→香港（返程航班）", start date:date "2026年5月5日 下午3:50", end date:date "2026年5月5日 下午6:45", description:"东京成田机场→香港国际机场 T1\n\n⚠️ 提前 2 小时到达机场（日本时间 13:50 前到达）", location:"成田机场"}
    end tell
end tell

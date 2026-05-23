/*
 Navicat Premium Data Transfer

 Source Server         : volcano
 Source Server Type    : MySQL
 Source Server Version : 80036
 Source Host           : localhost:3306
 Source Schema         : zhoushan_travel

 Target Server Type    : MySQL
 Target Server Version : 80036
 File Encoding         : 65001

 Date: 14/03/2026 14:29:59
*/

SET NAMES utf8mb4;
SET FOREIGN_KEY_CHECKS = 0;

-- ----------------------------
-- Table structure for foods
-- ----------------------------
DROP TABLE IF EXISTS `foods`;
CREATE TABLE `foods`  (
  `id` int NOT NULL AUTO_INCREMENT,
  `name` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `description` text CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL,
  `images` json NULL,
  `longitude` float NOT NULL,
  `latitude` float NOT NULL,
  `spot_id` int NULL DEFAULT NULL,
  `category` varchar(50) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL,
  `price_range` varchar(50) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL,
  `created_at` datetime(0) NULL DEFAULT NULL,
  PRIMARY KEY (`id`) USING BTREE,
  INDEX `spot_id`(`spot_id`) USING BTREE,
  CONSTRAINT `foods_ibfk_1` FOREIGN KEY (`spot_id`) REFERENCES `spots` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT
) ENGINE = InnoDB AUTO_INCREMENT = 13 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of foods
-- ----------------------------
INSERT INTO `foods` VALUES (1, '舟山带鱼', '舟山渔场特产，肉质鲜嫩，清蒸红烧皆宜，被誉为\"东海带鱼甲天下\"。', '[]', 122.298, 29.9539, 7, '海鲜', '40-80元', '2026-03-14 14:13:02');
INSERT INTO `foods` VALUES (2, '红膏呛蟹', '舟山传统名菜，选用膏满肉肥的梭子蟹腌制，蟹膏鲜红饱满，入口即化。', '[]', 122.298, 29.9545, 7, '海鲜', '60-120元', '2026-03-14 14:13:02');
INSERT INTO `foods` VALUES (3, '舟山海鲜面', '以新鲜海鲜为浇头的汤面，虾蟹贝类齐全，汤鲜味美，舟山人的早餐首选。', '[]', 122.107, 30.019, 6, '面食', '15-35元', '2026-03-14 14:13:02');
INSERT INTO `foods` VALUES (4, '葱油梭子蟹', '舟山家常名菜，鲜活梭子蟹清蒸后淋上滚烫葱油，鲜香四溢。', '[]', 122.391, 29.892, 2, '海鲜', '50-100元', '2026-03-14 14:13:02');
INSERT INTO `foods` VALUES (5, '普陀素斋', '普陀山寺院传统素食，以豆制品和山珍为原料，做工精细，清淡可口。', '[]', 122.385, 29.9855, 1, '素食', '20-50元', '2026-03-14 14:13:02');
INSERT INTO `foods` VALUES (6, '嵊泗贻贝', '嵊泗特产淡菜，个大肉厚，鲜甜爽口，是当地最具代表性的海鲜食材。', '[]', 122.451, 30.727, 4, '海鲜', '30-60元', '2026-03-14 14:13:02');
INSERT INTO `foods` VALUES (7, '舟山鱼丸', '手工鱼肉丸子，Q弹爽滑，汤汁鲜美，是舟山街头巷尾常见的传统小吃。', '[]', 122.106, 30.0185, 6, '小吃', '10-20元', '2026-03-14 14:13:02');
INSERT INTO `foods` VALUES (8, '倭井潭硬糕', '岱山传统糕点，口感酥硬，甜而不腻，是舟山著名的非遗特色小吃。', '[]', 122.204, 30.244, 9, '糕点', '10-25元', '2026-03-14 14:13:02');
INSERT INTO `foods` VALUES (9, '东极岛海螺', '东极岛海域野生海螺，个大肉肥，白灼蘸酱油醋最能体现原汁原味。', '[]', 122.703, 30.098, 3, '海鲜', '30-60元', '2026-03-14 14:13:02');
INSERT INTO `foods` VALUES (10, '桃花岛对虾', '桃花岛近海养殖对虾，肉质紧实弹牙，盐水白灼最为鲜美。', '[]', 122.217, 29.8505, 5, '海鲜', '40-80元', '2026-03-14 14:13:02');
INSERT INTO `foods` VALUES (11, '呛虾', '活虾用黄酒浸泡入味，生食鲜甜弹嫩，是舟山最具特色的生腌美食。', '[]', 122.298, 29.9542, 7, '海鲜', '50-90元', '2026-03-14 14:13:02');
INSERT INTO `foods` VALUES (12, '秀山泥螺', '秀山岛滩涂特产，腌制后口感脆嫩，咸鲜适口，是佐粥下饭的佳品。', '[]', 122.184, 30.1505, 10, '海鲜', '15-30元', '2026-03-14 14:13:02');

-- ----------------------------
-- Table structure for recognition_logs
-- ----------------------------
DROP TABLE IF EXISTS `recognition_logs`;
CREATE TABLE `recognition_logs`  (
  `id` int NOT NULL AUTO_INCREMENT,
  `user_id` int NOT NULL,
  `image_url` varchar(256) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL,
  `recognized_spot_id` int NULL DEFAULT NULL,
  `matched_route_id` int NULL DEFAULT NULL,
  `created_at` datetime(0) NULL DEFAULT NULL,
  PRIMARY KEY (`id`) USING BTREE,
  INDEX `user_id`(`user_id`) USING BTREE,
  INDEX `recognized_spot_id`(`recognized_spot_id`) USING BTREE,
  INDEX `matched_route_id`(`matched_route_id`) USING BTREE,
  CONSTRAINT `recognition_logs_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT,
  CONSTRAINT `recognition_logs_ibfk_2` FOREIGN KEY (`recognized_spot_id`) REFERENCES `spots` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT,
  CONSTRAINT `recognition_logs_ibfk_3` FOREIGN KEY (`matched_route_id`) REFERENCES `tour_routes` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT
) ENGINE = InnoDB AUTO_INCREMENT = 3 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of recognition_logs
-- ----------------------------
INSERT INTO `recognition_logs` VALUES (1, 2, '/media/e95cc75193ba41c8b50711d8ec77aed2.jpeg', 9, 5, '2026-03-14 14:16:43');
INSERT INTO `recognition_logs` VALUES (2, 2, '/media/6c541e1086204efd8de4eb15f7a23060.jpeg', 9, 5, '2026-03-14 14:21:34');

-- ----------------------------
-- Table structure for spots
-- ----------------------------
DROP TABLE IF EXISTS `spots`;
CREATE TABLE `spots`  (
  `id` int NOT NULL AUTO_INCREMENT,
  `name` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `description` text CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL,
  `images` json NULL,
  `longitude` float NOT NULL,
  `latitude` float NOT NULL,
  `category` varchar(50) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL,
  `opening_time` varchar(10) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL,
  `closing_time` varchar(10) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL,
  `crowd_level` int NULL DEFAULT NULL,
  `created_at` datetime(0) NULL DEFAULT NULL,
  PRIMARY KEY (`id`) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 11 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of spots
-- ----------------------------
INSERT INTO `spots` VALUES (1, '普陀山', '中国四大佛教名山之一，观音菩萨道场，拥有千年古刹和秀丽海岛风光。', '[]', 122.385, 29.9853, '佛教文化', '06:00', '18:00', 5, '2026-03-14 14:13:02');
INSERT INTO `spots` VALUES (2, '朱家尖', '国家级风景名胜区，以十里金沙、观音文化和海岛风光著称。', '[]', 122.391, 29.8917, '海滩沙滩', '07:00', '18:00', 4, '2026-03-14 14:13:02');
INSERT INTO `spots` VALUES (3, '东极岛', '中国最东端的住人岛屿，电影《后会无期》取景地，日出观赏胜地。', '[]', 122.703, 30.0978, '海岛风光', '00:00', '23:59', 2, '2026-03-14 14:13:02');
INSERT INTO `spots` VALUES (4, '嵊泗列岛', '全国唯一的列岛型国家级风景名胜区，碧海蓝天，渔村风情浓郁。', '[]', 122.451, 30.7267, '海岛风光', '00:00', '23:59', 3, '2026-03-14 14:13:02');
INSERT INTO `spots` VALUES (5, '桃花岛', '金庸笔下桃花岛原型，集海岛风光、武侠文化、佛教文化于一体。', '[]', 122.217, 29.85, '武侠文化', '07:30', '17:00', 3, '2026-03-14 14:13:02');
INSERT INTO `spots` VALUES (6, '定海古城', '中国唯一的海岛历史文化名城，拥有千年历史古街和鸦片战争遗址。', '[]', 122.107, 30.0186, '历史文化', '00:00', '23:59', 2, '2026-03-14 14:13:02');
INSERT INTO `spots` VALUES (7, '沈家门渔港', '世界三大群众渔港之一，夜排档闻名遐迩，体验最地道的舟山海鲜。', '[]', 122.298, 29.9539, '渔港风情', '00:00', '23:59', 4, '2026-03-14 14:13:02');
INSERT INTO `spots` VALUES (8, '花鸟岛', '嵊泗列岛最北端的小岛，拥有亚洲第二大灯塔，荧光海奇观令人向往。', '[]', 122.672, 30.845, '海岛风光', '00:00', '23:59', 1, '2026-03-14 14:13:02');
INSERT INTO `spots` VALUES (9, '岱山岛', '蓬莱仙岛传说发源地之一，拥有鹿栏晴沙等著名景点，盐文化底蕴深厚。', '[]', 122.204, 30.2439, '海岛风光', '00:00', '23:59', 2, '2026-03-14 14:13:02');
INSERT INTO `spots` VALUES (10, '秀山岛', '以滑泥主题公园闻名，是体验海岛休闲和泥地运动的好去处。', '[]', 122.183, 30.15, '休闲度假', '08:00', '17:00', 1, '2026-03-14 14:13:02');

-- ----------------------------
-- Table structure for tour_routes
-- ----------------------------
DROP TABLE IF EXISTS `tour_routes`;
CREATE TABLE `tour_routes`  (
  `id` int NOT NULL AUTO_INCREMENT,
  `name` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `description` text CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL,
  `route_type` varchar(50) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `spots` json NULL,
  `cover_image` varchar(256) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL,
  `created_at` datetime(0) NULL DEFAULT NULL,
  PRIMARY KEY (`id`) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 7 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of tour_routes
-- ----------------------------
INSERT INTO `tour_routes` VALUES (1, '经典佛教文化之旅', '感受普陀山千年佛教文化，游览朱家尖金沙海滩，体验舟山最经典的旅游线路。', '文化游', '[{\"name\": \"普陀山\", \"spot_id\": 1, \"latitude\": 29.9853, \"longitude\": 122.385}, {\"name\": \"朱家尖\", \"spot_id\": 2, \"latitude\": 29.8917, \"longitude\": 122.391}]', '', '2026-03-14 14:13:02');
INSERT INTO `tour_routes` VALUES (2, '东海秘境探岛游', '前往中国最东端的东极岛看日出，感受原生态海岛风光与渔村慢生活。', '探险游', '[{\"name\": \"东极岛\", \"spot_id\": 3, \"latitude\": 30.0978, \"longitude\": 122.703}, {\"name\": \"花鸟岛\", \"spot_id\": 8, \"latitude\": 30.845, \"longitude\": 122.672}]', '', '2026-03-14 14:13:02');
INSERT INTO `tour_routes` VALUES (3, '嵊泗碧海度假游', '漫步嵊泗列岛，追寻花鸟岛荧光海，享受远离喧嚣的海岛慢时光。', '度假游', '[{\"name\": \"嵊泗列岛\", \"spot_id\": 4, \"latitude\": 30.7267, \"longitude\": 122.451}, {\"name\": \"花鸟岛\", \"spot_id\": 8, \"latitude\": 30.845, \"longitude\": 122.672}]', '', '2026-03-14 14:13:02');
INSERT INTO `tour_routes` VALUES (4, '武侠海岛浪漫游', '探访金庸笔下桃花岛，漫步定海古城百年老街，品味舟山人文底蕴。', '文化游', '[{\"name\": \"桃花岛\", \"spot_id\": 5, \"latitude\": 29.85, \"longitude\": 122.217}, {\"name\": \"定海古城\", \"spot_id\": 6, \"latitude\": 30.0186, \"longitude\": 122.107}]', '', '2026-03-14 14:13:02');
INSERT INTO `tour_routes` VALUES (5, '海岛全景环游', '一次打卡舟山多座经典岛屿，从朱家尖到岱山再到秀山，尽览海岛风情。', '环岛游', '[{\"name\": \"朱家尖\", \"spot_id\": 2, \"latitude\": 29.8917, \"longitude\": 122.391}, {\"name\": \"岱山岛\", \"spot_id\": 9, \"latitude\": 30.2439, \"longitude\": 122.204}, {\"name\": \"秀山岛\", \"spot_id\": 10, \"latitude\": 30.15, \"longitude\": 122.183}]', '', '2026-03-14 14:13:02');
INSERT INTO `tour_routes` VALUES (6, '渔港海鲜美食游', '逛沈家门夜排档，游定海古城，品尝最正宗的舟山海鲜盛宴。', '美食游', '[{\"name\": \"沈家门渔港\", \"spot_id\": 7, \"latitude\": 29.9539, \"longitude\": 122.298}, {\"name\": \"定海古城\", \"spot_id\": 6, \"latitude\": 30.0186, \"longitude\": 122.107}]', '', '2026-03-14 14:13:02');

-- ----------------------------
-- Table structure for users
-- ----------------------------
DROP TABLE IF EXISTS `users`;
CREATE TABLE `users`  (
  `id` int NOT NULL AUTO_INCREMENT,
  `phone` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `password_hash` varchar(256) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `nickname` varchar(50) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL,
  `avatar` varchar(256) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL,
  `role` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL,
  `is_active` tinyint(1) NULL DEFAULT NULL,
  `created_at` datetime(0) NULL DEFAULT NULL,
  PRIMARY KEY (`id`) USING BTREE,
  UNIQUE INDEX `phone`(`phone`) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 3 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of users
-- ----------------------------
INSERT INTO `users` VALUES (1, 'admin', 'scrypt:32768:8:1$XP0eLq5zHQX0kCxb$c95b41b03294e98fe9e2d83765a58dbc44d920705c9649fce3cc9cd955380bea298151996a7f23d71ffa6e9304465dce628022d535aef883d97d43b739590045', '管理员', '', 'admin', 1, '2026-03-14 14:09:04');
INSERT INTO `users` VALUES (2, 'user', 'scrypt:32768:8:1$W8o1elZ3kjEQ5I0B$9e11f093a34357470eb1ad47ba8724f5f6416f3231dd077d092d297ea2ba2a5d187716988e7c4f39afa463df031c072df0e08e6e331ea84442c30289b4158199', '小芳', '', 'user', 1, '2026-03-14 14:09:35');

-- ----------------------------
-- Table structure for visit_logs
-- ----------------------------
DROP TABLE IF EXISTS `visit_logs`;
CREATE TABLE `visit_logs`  (
  `id` int NOT NULL AUTO_INCREMENT,
  `ip` varchar(50) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL,
  `path` varchar(256) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL,
  `created_at` datetime(0) NULL DEFAULT NULL,
  PRIMARY KEY (`id`) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 3 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of visit_logs
-- ----------------------------
INSERT INTO `visit_logs` VALUES (1, '127.0.0.1', '/admin/dashboard', '2026-03-14 14:27:37');
INSERT INTO `visit_logs` VALUES (2, '127.0.0.1', '/admin/dashboard', '2026-03-14 14:28:35');
INSERT INTO `visit_logs` VALUES (3, '127.0.0.1', '/admin/dashboard', '2026-03-14 14:29:22');
INSERT INTO `visit_logs` VALUES (4, '127.0.0.1', '/admin/dashboard', '2026-03-14 14:29:23');
INSERT INTO `visit_logs` VALUES (5, '127.0.0.1', '/admin/spots', '2026-03-14 14:29:39');
INSERT INTO `visit_logs` VALUES (6, '127.0.0.1', '/admin/dashboard', '2026-03-14 14:29:40');

-- ----------------------------
-- Table structure for weather_tides
-- ----------------------------
DROP TABLE IF EXISTS `weather_tides`;
CREATE TABLE `weather_tides`  (
  `id` int NOT NULL AUTO_INCREMENT,
  `date` date NOT NULL,
  `weather` varchar(50) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL,
  `temp_high` int NULL DEFAULT NULL,
  `temp_low` int NULL DEFAULT NULL,
  `wind` varchar(50) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL,
  `humidity` int NULL DEFAULT NULL,
  `high_tide_1` varchar(10) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL,
  `low_tide_1` varchar(10) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL,
  `high_tide_2` varchar(10) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL,
  `low_tide_2` varchar(10) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL,
  `tide_height_high` float NULL DEFAULT NULL,
  `tide_height_low` float NULL DEFAULT NULL,
  `created_at` datetime(0) NULL DEFAULT NULL,
  PRIMARY KEY (`id`) USING BTREE,
  UNIQUE INDEX `ix_weather_tides_date`(`date`) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 9 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of weather_tides
-- ----------------------------
INSERT INTO `weather_tides` VALUES (1, '2026-03-14', '阴', 17, 13, '北风4级', 76, '05:13', '10:31', '16:53', '22:00', 2.6, 0.6, '2026-03-14 14:09:10');
INSERT INTO `weather_tides` VALUES (2, '2026-03-15', '阵雨', 19, 15, '东南风2级', 80, '04:49', '10:38', '18:54', '23:28', 3.5, 1, '2026-03-14 14:09:10');
INSERT INTO `weather_tides` VALUES (3, '2026-03-16', '小雨', 20, 12, '东南风2级', 75, '06:51', '11:38', '16:37', '23:49', 3, 0.8, '2026-03-14 14:09:10');
INSERT INTO `weather_tides` VALUES (4, '2026-03-17', '阵雨', 17, 9, '东北风3级', 79, '04:19', '10:46', '16:53', '22:20', 4.2, 0.9, '2026-03-14 14:09:10');
INSERT INTO `weather_tides` VALUES (5, '2026-03-18', '小雨', 22, 9, '东风3级', 83, '05:46', '12:00', '18:34', '22:24', 4, 0.4, '2026-03-14 14:09:10');
INSERT INTO `weather_tides` VALUES (6, '2026-03-19', '多云转晴', 17, 9, '东北风3级', 69, '06:47', '11:53', '18:42', '22:57', 4, 0.9, '2026-03-14 14:09:10');
INSERT INTO `weather_tides` VALUES (7, '2026-03-20', '多云转晴', 23, 14, '东南风2级', 60, '05:19', '11:14', '18:06', '23:12', 4.3, 0.5, '2026-03-14 14:09:10');
INSERT INTO `weather_tides` VALUES (8, '2026-03-21', '阴', 19, 15, '西南风2级', 74, '05:49', '12:55', '17:03', '23:08', 3.1, 1.2, '2026-03-14 14:09:10');

SET FOREIGN_KEY_CHECKS = 1;

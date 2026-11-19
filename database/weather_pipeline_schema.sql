-- MySQL dump 10.13  Distrib 8.0.45, for Win64 (x86_64)
--
-- Host: localhost    Database: weather_pipeline
-- ------------------------------------------------------
-- Server version	8.0.45

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!50503 SET NAMES utf8 */;
/*!40103 SET @OLD_TIME_ZONE=@@TIME_ZONE */;
/*!40103 SET TIME_ZONE='+00:00' */;
/*!40014 SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;

--
-- Table structure for table `cities`
--

DROP TABLE IF EXISTS `cities`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `cities` (
  `id` int NOT NULL AUTO_INCREMENT,
  `name` varchar(50) NOT NULL,
  `latitude` decimal(8,4) NOT NULL,
  `longitude` decimal(8,4) NOT NULL,
  `location_id` bigint DEFAULT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `name` (`name`)
) ENGINE=InnoDB AUTO_INCREMENT=6 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `data_quality_logs`
--

DROP TABLE IF EXISTS `data_quality_logs`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `data_quality_logs` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `pipeline_run_id` int DEFAULT NULL,
  `city_id` int DEFAULT NULL,
  `location_id` bigint DEFAULT NULL,
  `source` varchar(30) DEFAULT NULL,
  `table_name` varchar(50) DEFAULT NULL,
  `record_identifier` varchar(150) DEFAULT NULL,
  `issue_type` varchar(50) NOT NULL,
  `severity` varchar(20) DEFAULT 'WARNING',
  `issue_details` text,
  `detected_at` datetime DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  KEY `pipeline_run_id` (`pipeline_run_id`),
  KEY `city_id` (`city_id`),
  KEY `location_id` (`location_id`),
  KEY `idx_quality_detected` (`detected_at`),
  CONSTRAINT `data_quality_logs_ibfk_1` FOREIGN KEY (`pipeline_run_id`) REFERENCES `pipeline_runs` (`id`),
  CONSTRAINT `data_quality_logs_ibfk_2` FOREIGN KEY (`city_id`) REFERENCES `cities` (`id`),
  CONSTRAINT `data_quality_logs_ibfk_3` FOREIGN KEY (`location_id`) REFERENCES `locations` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `forecasts`
--

DROP TABLE IF EXISTS `forecasts`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `forecasts` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `city_id` int NOT NULL,
  `issued_at` datetime NOT NULL,
  `target_at` datetime NOT NULL,
  `temperature_c` decimal(5,1) DEFAULT NULL,
  `humidity_pct` smallint DEFAULT NULL,
  `precipitation_mm` decimal(6,2) DEFAULT NULL,
  `wind_speed_kmh` decimal(5,1) DEFAULT NULL,
  `wind_direction_deg` smallint DEFAULT NULL,
  `pm2_5` decimal(6,1) DEFAULT NULL,
  `pm10` decimal(6,1) DEFAULT NULL,
  `us_aqi` smallint DEFAULT NULL,
  `ozone` decimal(6,1) DEFAULT NULL,
  `nitrogen_dioxide` decimal(6,1) DEFAULT NULL,
  `location_id` bigint DEFAULT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `uq_forecast` (`city_id`,`issued_at`,`target_at`),
  KEY `idx_forecasts_location_time` (`location_id`,`target_at`),
  KEY `idx_forecasts_issued_at` (`issued_at`),
  CONSTRAINT `fk_forecasts_location` FOREIGN KEY (`location_id`) REFERENCES `locations` (`id`),
  CONSTRAINT `forecasts_ibfk_1` FOREIGN KEY (`city_id`) REFERENCES `cities` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=582 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `locations`
--

DROP TABLE IF EXISTS `locations`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `locations` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `location_name` varchar(150) NOT NULL,
  `city` varchar(100) DEFAULT NULL,
  `state` varchar(100) DEFAULT NULL,
  `country` varchar(100) DEFAULT NULL,
  `latitude` decimal(10,6) NOT NULL,
  `longitude` decimal(10,6) NOT NULL,
  `source` varchar(30) DEFAULT 'user_search',
  `created_at` datetime DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  UNIQUE KEY `uq_location_coordinates` (`latitude`,`longitude`)
) ENGINE=InnoDB AUTO_INCREMENT=6 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `pipeline_runs`
--

DROP TABLE IF EXISTS `pipeline_runs`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `pipeline_runs` (
  `id` int NOT NULL AUTO_INCREMENT,
  `started_at` datetime NOT NULL,
  `finished_at` datetime DEFAULT NULL,
  `status` varchar(10) NOT NULL,
  `rows_loaded` int NOT NULL DEFAULT '0',
  `rows_rejected` int NOT NULL DEFAULT '0',
  `error_message` text,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `raw_responses`
--

DROP TABLE IF EXISTS `raw_responses`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `raw_responses` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `city_id` int NOT NULL,
  `source` varchar(20) NOT NULL,
  `fetched_at` datetime NOT NULL,
  `payload` json NOT NULL,
  `location_id` bigint DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `city_id` (`city_id`),
  KEY `idx_raw_location_fetched` (`location_id`,`fetched_at`),
  CONSTRAINT `fk_raw_location` FOREIGN KEY (`location_id`) REFERENCES `locations` (`id`),
  CONSTRAINT `raw_responses_ibfk_1` FOREIGN KEY (`city_id`) REFERENCES `cities` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=25 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `readings`
--

DROP TABLE IF EXISTS `readings`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `readings` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `city_id` int NOT NULL,
  `observed_at` datetime NOT NULL,
  `temperature_c` decimal(5,1) DEFAULT NULL,
  `humidity_pct` smallint DEFAULT NULL,
  `precipitation_mm` decimal(6,2) DEFAULT NULL,
  `wind_speed_kmh` decimal(5,1) DEFAULT NULL,
  `wind_direction_deg` smallint DEFAULT NULL,
  `pm2_5` decimal(6,1) DEFAULT NULL,
  `pm10` decimal(6,1) DEFAULT NULL,
  `us_aqi` smallint DEFAULT NULL,
  `ozone` decimal(6,1) DEFAULT NULL,
  `nitrogen_dioxide` decimal(6,1) DEFAULT NULL,
  `location_id` bigint DEFAULT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `uq_reading` (`city_id`,`observed_at`),
  KEY `idx_readings_location_time` (`location_id`,`observed_at`),
  CONSTRAINT `fk_readings_location` FOREIGN KEY (`location_id`) REFERENCES `locations` (`id`),
  CONSTRAINT `readings_ibfk_1` FOREIGN KEY (`city_id`) REFERENCES `cities` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;

-- Dump completed on 2026-11-19 18:20:02

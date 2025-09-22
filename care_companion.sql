-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Host: 127.0.0.1
-- Generation Time: Sep 22, 2025 at 07:50 PM
-- Server version: 10.4.32-MariaDB
-- PHP Version: 8.0.30

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `care_companion`
--

-- --------------------------------------------------------

--
-- Table structure for table `alerts_alertlog`
--

CREATE TABLE `alerts_alertlog` (
  `id` bigint(20) NOT NULL,
  `action` varchar(50) NOT NULL,
  `performed_by` varchar(100) NOT NULL,
  `notes` longtext NOT NULL,
  `timestamp` datetime(6) NOT NULL,
  `alert_id` bigint(20) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `alerts_alertlog`
--

INSERT INTO `alerts_alertlog` (`id`, `action`, `performed_by`, `notes`, `timestamp`, `alert_id`) VALUES
(1, 'Created', 'System', 'Panic button triggered by patient', '2025-09-21 17:32:18.176955', 1);

-- --------------------------------------------------------

--
-- Table structure for table `alerts_emergencyalert`
--

CREATE TABLE `alerts_emergencyalert` (
  `id` bigint(20) NOT NULL,
  `alert_type` varchar(30) NOT NULL,
  `priority` varchar(10) NOT NULL,
  `title` varchar(200) NOT NULL,
  `message` longtext NOT NULL,
  `location` varchar(200) NOT NULL,
  `is_acknowledged` tinyint(1) NOT NULL,
  `is_resolved` tinyint(1) NOT NULL,
  `created_at` datetime(6) NOT NULL,
  `acknowledged_at` datetime(6) DEFAULT NULL,
  `resolved_at` datetime(6) DEFAULT NULL,
  `acknowledged_by` varchar(100) NOT NULL,
  `resolution_notes` longtext NOT NULL,
  `patient_id` bigint(20) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `alerts_emergencyalert`
--

INSERT INTO `alerts_emergencyalert` (`id`, `alert_type`, `priority`, `title`, `message`, `location`, `is_acknowledged`, `is_resolved`, `created_at`, `acknowledged_at`, `resolved_at`, `acknowledged_by`, `resolution_notes`, `patient_id`) VALUES
(1, 'PANIC_BUTTON', 'CRITICAL', 'Panic Button Activated', 'Patient John Doe has activated the panic button. Immediate assistance required.', 'Dashboard', 0, 0, '2025-09-21 17:32:18.172972', NULL, NULL, '', '', 1);

-- --------------------------------------------------------

--
-- Table structure for table `alerts_notificationsettings`
--

CREATE TABLE `alerts_notificationsettings` (
  `id` bigint(20) NOT NULL,
  `notification_type` varchar(20) NOT NULL,
  `is_enabled` tinyint(1) NOT NULL,
  `contact_info` varchar(200) NOT NULL,
  `send_vital_alerts` tinyint(1) NOT NULL,
  `send_medication_reminders` tinyint(1) NOT NULL,
  `send_emergency_alerts` tinyint(1) NOT NULL,
  `send_system_alerts` tinyint(1) NOT NULL,
  `created_at` datetime(6) NOT NULL,
  `updated_at` datetime(6) NOT NULL,
  `patient_id` bigint(20) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Table structure for table `auth_group`
--

CREATE TABLE `auth_group` (
  `id` int(11) NOT NULL,
  `name` varchar(150) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Table structure for table `auth_group_permissions`
--

CREATE TABLE `auth_group_permissions` (
  `id` bigint(20) NOT NULL,
  `group_id` int(11) NOT NULL,
  `permission_id` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Table structure for table `auth_permission`
--

CREATE TABLE `auth_permission` (
  `id` int(11) NOT NULL,
  `name` varchar(255) NOT NULL,
  `content_type_id` int(11) NOT NULL,
  `codename` varchar(100) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `auth_permission`
--

INSERT INTO `auth_permission` (`id`, `name`, `content_type_id`, `codename`) VALUES
(1, 'Can add log entry', 1, 'add_logentry'),
(2, 'Can change log entry', 1, 'change_logentry'),
(3, 'Can delete log entry', 1, 'delete_logentry'),
(4, 'Can view log entry', 1, 'view_logentry'),
(5, 'Can add permission', 2, 'add_permission'),
(6, 'Can change permission', 2, 'change_permission'),
(7, 'Can delete permission', 2, 'delete_permission'),
(8, 'Can view permission', 2, 'view_permission'),
(9, 'Can add group', 3, 'add_group'),
(10, 'Can change group', 3, 'change_group'),
(11, 'Can delete group', 3, 'delete_group'),
(12, 'Can view group', 3, 'view_group'),
(13, 'Can add user', 4, 'add_user'),
(14, 'Can change user', 4, 'change_user'),
(15, 'Can delete user', 4, 'delete_user'),
(16, 'Can view user', 4, 'view_user'),
(17, 'Can add content type', 5, 'add_contenttype'),
(18, 'Can change content type', 5, 'change_contenttype'),
(19, 'Can delete content type', 5, 'delete_contenttype'),
(20, 'Can view content type', 5, 'view_contenttype'),
(21, 'Can add session', 6, 'add_session'),
(22, 'Can change session', 6, 'change_session'),
(23, 'Can delete session', 6, 'delete_session'),
(24, 'Can view session', 6, 'view_session'),
(25, 'Can add Health Log', 7, 'add_healthlog'),
(26, 'Can change Health Log', 7, 'change_healthlog'),
(27, 'Can delete Health Log', 7, 'delete_healthlog'),
(28, 'Can view Health Log', 7, 'view_healthlog'),
(29, 'Can add Dashboard Settings', 8, 'add_dashboardsettings'),
(30, 'Can change Dashboard Settings', 8, 'change_dashboardsettings'),
(31, 'Can delete Dashboard Settings', 8, 'delete_dashboardsettings'),
(32, 'Can view Dashboard Settings', 8, 'view_dashboardsettings'),
(33, 'Can add Sensor Type', 9, 'add_sensortype'),
(34, 'Can change Sensor Type', 9, 'change_sensortype'),
(35, 'Can delete Sensor Type', 9, 'delete_sensortype'),
(36, 'Can view Sensor Type', 9, 'view_sensortype'),
(37, 'Can add Sensor Reading', 10, 'add_sensorreading'),
(38, 'Can change Sensor Reading', 10, 'change_sensorreading'),
(39, 'Can delete Sensor Reading', 10, 'delete_sensorreading'),
(40, 'Can view Sensor Reading', 10, 'view_sensorreading'),
(41, 'Can add Vital Reading', 11, 'add_vitalreading'),
(42, 'Can change Vital Reading', 11, 'change_vitalreading'),
(43, 'Can delete Vital Reading', 11, 'delete_vitalreading'),
(44, 'Can view Vital Reading', 11, 'view_vitalreading'),
(45, 'Can add Alert', 12, 'add_alert'),
(46, 'Can change Alert', 12, 'change_alert'),
(47, 'Can delete Alert', 12, 'delete_alert'),
(48, 'Can view Alert', 12, 'view_alert'),
(49, 'Can add Patient', 13, 'add_patient'),
(50, 'Can change Patient', 13, 'change_patient'),
(51, 'Can delete Patient', 13, 'delete_patient'),
(52, 'Can view Patient', 13, 'view_patient'),
(53, 'Can add Caregiver', 14, 'add_caregiver'),
(54, 'Can change Caregiver', 14, 'change_caregiver'),
(55, 'Can delete Caregiver', 14, 'delete_caregiver'),
(56, 'Can view Caregiver', 14, 'view_caregiver'),
(57, 'Can add Patient-Caregiver Assignment', 15, 'add_patientcaregiver'),
(58, 'Can change Patient-Caregiver Assignment', 15, 'change_patientcaregiver'),
(59, 'Can delete Patient-Caregiver Assignment', 15, 'delete_patientcaregiver'),
(60, 'Can view Patient-Caregiver Assignment', 15, 'view_patientcaregiver'),
(61, 'Can add Medication', 16, 'add_medication'),
(62, 'Can change Medication', 16, 'change_medication'),
(63, 'Can delete Medication', 16, 'delete_medication'),
(64, 'Can view Medication', 16, 'view_medication'),
(65, 'Can add Patient Medication', 17, 'add_patientmedication'),
(66, 'Can change Patient Medication', 17, 'change_patientmedication'),
(67, 'Can delete Patient Medication', 17, 'delete_patientmedication'),
(68, 'Can view Patient Medication', 17, 'view_patientmedication'),
(69, 'Can add Medication Reminder', 18, 'add_medicationreminder'),
(70, 'Can change Medication Reminder', 18, 'change_medicationreminder'),
(71, 'Can delete Medication Reminder', 18, 'delete_medicationreminder'),
(72, 'Can view Medication Reminder', 18, 'view_medicationreminder'),
(73, 'Can add Medication Compartment', 19, 'add_medicationcompartment'),
(74, 'Can change Medication Compartment', 19, 'change_medicationcompartment'),
(75, 'Can delete Medication Compartment', 19, 'delete_medicationcompartment'),
(76, 'Can view Medication Compartment', 19, 'view_medicationcompartment'),
(77, 'Can add Emergency Alert', 20, 'add_emergencyalert'),
(78, 'Can change Emergency Alert', 20, 'change_emergencyalert'),
(79, 'Can delete Emergency Alert', 20, 'delete_emergencyalert'),
(80, 'Can view Emergency Alert', 20, 'view_emergencyalert'),
(81, 'Can add Notification Setting', 21, 'add_notificationsettings'),
(82, 'Can change Notification Setting', 21, 'change_notificationsettings'),
(83, 'Can delete Notification Setting', 21, 'delete_notificationsettings'),
(84, 'Can view Notification Setting', 21, 'view_notificationsettings'),
(85, 'Can add Alert Log', 22, 'add_alertlog'),
(86, 'Can change Alert Log', 22, 'change_alertlog'),
(87, 'Can delete Alert Log', 22, 'delete_alertlog'),
(88, 'Can view Alert Log', 22, 'view_alertlog');

-- --------------------------------------------------------

--
-- Table structure for table `auth_user`
--

CREATE TABLE `auth_user` (
  `id` int(11) NOT NULL,
  `password` varchar(128) NOT NULL,
  `last_login` datetime(6) DEFAULT NULL,
  `is_superuser` tinyint(1) NOT NULL,
  `username` varchar(150) NOT NULL,
  `first_name` varchar(150) NOT NULL,
  `last_name` varchar(150) NOT NULL,
  `email` varchar(254) NOT NULL,
  `is_staff` tinyint(1) NOT NULL,
  `is_active` tinyint(1) NOT NULL,
  `date_joined` datetime(6) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `auth_user`
--

INSERT INTO `auth_user` (`id`, `password`, `last_login`, `is_superuser`, `username`, `first_name`, `last_name`, `email`, `is_staff`, `is_active`, `date_joined`) VALUES
(1, 'pbkdf2_sha256$600000$t4YQKDaGPS3yG9UT7EWPLg$bZtbZnQP8IbbYntL/8weAAS0eH+/b78kdxQELIhTYBc=', '2025-09-22 04:37:40.044695', 1, 'Tonmoy', '', '', 'i.m.tanjamul@gmail.com', 1, 1, '2025-09-21 17:17:59.194520'),
(2, 'pbkdf2_sha256$600000$vcmtDCzUHf9N094YgZbsCa$Hn98K6xGFhztPEtCPV1FgZbSAvY+9JilaTkaGyIbUjw=', NULL, 0, 'testuser', '', '', 'test@example.com', 0, 1, '2025-09-21 17:29:41.988889'),
(4, 'pbkdf2_sha256$600000$uhJHaKzEyDIYRP6cQyUV5b$tmwNZKLzGqo9PR20zE9DSaFHp2aHfU5DEL4s4DLzn4U=', NULL, 0, 'tanjamul', 'Md.Tanzamul', 'Azad', 'mazad223863@bscse.uiu.ac.bd', 0, 1, '2025-09-21 17:55:39.017409'),
(5, 'pbkdf2_sha256$600000$fX10H8ccyrDcG1ep18l59z$ZU8GxMETAiZSF28UoToTcn5w9VInhJqal2/QKlPHR7Q=', '2025-09-21 18:01:05.963075', 0, 'tanjamul07', 'tanvir', 'rabby', 'tanjamulazad29@gmail.com', 0, 1, '2025-09-21 18:01:05.621185'),
(6, 'pbkdf2_sha256$600000$SGQWk0Fs9Xal6CBKGBcwn1$h4kJ6Ptr/hHttUfYFGAzC69IZ5NFuTQfQJKbsx7N/xw=', '2025-09-21 18:59:48.261642', 0, 'tat007', 'Md.Tanzamul', 'Azad', 'tanjamultonmoy007@gmail.com', 0, 1, '2025-09-21 18:08:03.301360'),
(7, 'pbkdf2_sha256$600000$DyhHWjN1BFFXhhwDut8mlm$nv89odhSSAgvnS0GmHCDMepQY8DRonWMemxz2NOnWKg=', '2025-09-22 17:36:20.997862', 0, 'az_lab69', 'Azfar', 'Labib', 'azfarlabib@gmail.com', 0, 1, '2025-09-22 17:36:20.647519');

-- --------------------------------------------------------

--
-- Table structure for table `auth_user_groups`
--

CREATE TABLE `auth_user_groups` (
  `id` bigint(20) NOT NULL,
  `user_id` int(11) NOT NULL,
  `group_id` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Table structure for table `auth_user_user_permissions`
--

CREATE TABLE `auth_user_user_permissions` (
  `id` bigint(20) NOT NULL,
  `user_id` int(11) NOT NULL,
  `permission_id` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Table structure for table `dashboard_dashboardsettings`
--

CREATE TABLE `dashboard_dashboardsettings` (
  `id` bigint(20) NOT NULL,
  `theme` varchar(20) NOT NULL,
  `show_temperature` tinyint(1) NOT NULL,
  `show_pulse` tinyint(1) NOT NULL,
  `show_blood_pressure` tinyint(1) NOT NULL,
  `show_oxygen` tinyint(1) NOT NULL,
  `show_weight` tinyint(1) NOT NULL,
  `chart_type` varchar(20) NOT NULL,
  `refresh_interval` int(11) NOT NULL,
  `created_at` datetime(6) NOT NULL,
  `updated_at` datetime(6) NOT NULL,
  `patient_id` bigint(20) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Table structure for table `dashboard_healthlog`
--

CREATE TABLE `dashboard_healthlog` (
  `id` bigint(20) NOT NULL,
  `date` date NOT NULL,
  `period` varchar(20) NOT NULL,
  `temperature` double DEFAULT NULL,
  `pulse_rate` int(11) DEFAULT NULL,
  `blood_pressure_systolic` int(11) DEFAULT NULL,
  `blood_pressure_diastolic` int(11) DEFAULT NULL,
  `oxygen_saturation` double DEFAULT NULL,
  `weight` double DEFAULT NULL,
  `notes` longtext NOT NULL,
  `mood` varchar(50) NOT NULL,
  `energy_level` int(11) DEFAULT NULL,
  `sleep_hours` double DEFAULT NULL,
  `created_at` datetime(6) NOT NULL,
  `updated_at` datetime(6) NOT NULL,
  `patient_id` bigint(20) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Table structure for table `django_admin_log`
--

CREATE TABLE `django_admin_log` (
  `id` int(11) NOT NULL,
  `action_time` datetime(6) NOT NULL,
  `object_id` longtext DEFAULT NULL,
  `object_repr` varchar(200) NOT NULL,
  `action_flag` smallint(5) UNSIGNED NOT NULL CHECK (`action_flag` >= 0),
  `change_message` longtext NOT NULL,
  `content_type_id` int(11) DEFAULT NULL,
  `user_id` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Table structure for table `django_content_type`
--

CREATE TABLE `django_content_type` (
  `id` int(11) NOT NULL,
  `app_label` varchar(100) NOT NULL,
  `model` varchar(100) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `django_content_type`
--

INSERT INTO `django_content_type` (`id`, `app_label`, `model`) VALUES
(1, 'admin', 'logentry'),
(22, 'alerts', 'alertlog'),
(20, 'alerts', 'emergencyalert'),
(21, 'alerts', 'notificationsettings'),
(3, 'auth', 'group'),
(2, 'auth', 'permission'),
(4, 'auth', 'user'),
(5, 'contenttypes', 'contenttype'),
(8, 'dashboard', 'dashboardsettings'),
(7, 'dashboard', 'healthlog'),
(16, 'medications', 'medication'),
(19, 'medications', 'medicationcompartment'),
(18, 'medications', 'medicationreminder'),
(17, 'medications', 'patientmedication'),
(14, 'patients', 'caregiver'),
(13, 'patients', 'patient'),
(15, 'patients', 'patientcaregiver'),
(12, 'sensors', 'alert'),
(10, 'sensors', 'sensorreading'),
(9, 'sensors', 'sensortype'),
(11, 'sensors', 'vitalreading'),
(6, 'sessions', 'session');

-- --------------------------------------------------------

--
-- Table structure for table `django_migrations`
--

CREATE TABLE `django_migrations` (
  `id` bigint(20) NOT NULL,
  `app` varchar(255) NOT NULL,
  `name` varchar(255) NOT NULL,
  `applied` datetime(6) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `django_migrations`
--

INSERT INTO `django_migrations` (`id`, `app`, `name`, `applied`) VALUES
(1, 'contenttypes', '0001_initial', '2025-09-21 17:13:10.219490'),
(2, 'auth', '0001_initial', '2025-09-21 17:13:10.619068'),
(3, 'admin', '0001_initial', '2025-09-21 17:13:10.718925'),
(4, 'admin', '0002_logentry_remove_auto_add', '2025-09-21 17:13:10.724884'),
(5, 'admin', '0003_logentry_add_action_flag_choices', '2025-09-21 17:13:10.728485'),
(6, 'contenttypes', '0002_remove_content_type_name', '2025-09-21 17:13:10.777071'),
(7, 'auth', '0002_alter_permission_name_max_length', '2025-09-21 17:13:10.818884'),
(8, 'auth', '0003_alter_user_email_max_length', '2025-09-21 17:13:10.829039'),
(9, 'auth', '0004_alter_user_username_opts', '2025-09-21 17:13:10.833004'),
(10, 'auth', '0005_alter_user_last_login_null', '2025-09-21 17:13:10.865233'),
(11, 'auth', '0006_require_contenttypes_0002', '2025-09-21 17:13:10.868533'),
(12, 'auth', '0007_alter_validators_add_error_messages', '2025-09-21 17:13:10.872960'),
(13, 'auth', '0008_alter_user_username_max_length', '2025-09-21 17:13:10.881366'),
(14, 'auth', '0009_alter_user_last_name_max_length', '2025-09-21 17:13:10.893059'),
(15, 'auth', '0010_alter_group_name_max_length', '2025-09-21 17:13:10.903052'),
(16, 'auth', '0011_update_proxy_permissions', '2025-09-21 17:13:10.914900'),
(17, 'auth', '0012_alter_user_first_name_max_length', '2025-09-21 17:13:10.923320'),
(18, 'sessions', '0001_initial', '2025-09-21 17:13:10.949209'),
(19, 'patients', '0001_initial', '2025-09-21 17:21:45.372588'),
(20, 'alerts', '0001_initial', '2025-09-21 17:21:45.546492'),
(21, 'dashboard', '0001_initial', '2025-09-21 17:21:45.670627'),
(22, 'medications', '0001_initial', '2025-09-21 17:21:45.866764'),
(23, 'sensors', '0001_initial', '2025-09-21 17:21:46.066487'),
(24, 'patients', '0002_alter_patient_blood_type', '2025-09-21 18:01:46.147932');

-- --------------------------------------------------------

--
-- Table structure for table `django_session`
--

CREATE TABLE `django_session` (
  `session_key` varchar(40) NOT NULL,
  `session_data` longtext NOT NULL,
  `expire_date` datetime(6) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `django_session`
--

INSERT INTO `django_session` (`session_key`, `session_data`, `expire_date`) VALUES
('0kiddmx05ekaorx3ad0t72merymrrgqi', '.eJxVjEEOwiAQRe_C2pAwQAWX7j0DmWEGqRqalHZlvLtt0oVu_3vvv1XCdalp7TKnkdVFGXX63QjzU9oO-IHtPuk8tWUeSe-KPmjXt4nldT3cv4OKvW41ROLMVBAHEAbwYgeBcjY2RgGw5EKQWByiI3QFrPEcYZNicN6arD5fAq04Bw:1v0PFB:o45_w4-KKdboNBjZIF4a8QWrOZF0LIIVWo0U9bH_-fY', '2025-10-05 18:57:05.614431'),
('2n15apddlxj9gi4btkgoilp7cfmlzj86', '.eJxVjEEOwiAQRe_C2pAwQAWX7j0DmWEGqRqalHZlvLtt0oVu_3vvv1XCdalp7TKnkdVFGXX63QjzU9oO-IHtPuk8tWUeSe-KPmjXt4nldT3cv4OKvW41ROLMVBAHEAbwYgeBcjY2RgGw5EKQWByiI3QFrPEcYZNicN6arD5fAq04Bw:1v0Ni8:ck2Tx6yJV9Z6YbS3CSmKaqLGHBm6EfEirVxTUDDse1g', '2025-10-05 17:18:52.376990'),
('4d4u02mst5o6wh9gyq4mx7xz3xt2aqtu', '.eJxVjEEOgjAQRe_StWlgoC1l6d4zNNPOIFXTEgqJxnh3xbDQ7X_vv6dwuC6jWwvPLpLohRaH381juHLaAF0wnbMMOS1z9HJT5E6LPGXi23F3_wIjlvHzRsM1BCCkFjlYBN9pxQM2DQwwWG2MthpbUoZBKzJBQQesK9uYykP9jRYuJebk-D7F-SH66vUGp-c_HA:1v0P9T:gimY499h90n_lUBzuI9Y00V1JmX4WqAObhho9ZpFSUI', '2025-10-05 18:51:11.412851'),
('9sii95sw23e1rb07l6u01sfvwsiigqzj', '.eJxVjEEOwiAQRe_C2hAZaC1duvcMZGAGixpoSptojHe3TbrQ7X_vv7dwuMyDWypPLpHohRKH381juHPeAN0wX4sMJc9T8nJT5E6rvBTix3l3_wID1mF9g_UUyEfEFpgAGtYtQzwpbS0DaG-6jm00iMajiaBVQxZWyXam0Sps0cq1ppIdP8c0vUR__HwBrYA_RA:1v0PDb:fo7HTEctGRKqN_WsQJoeilvTKShO2NbuXhY28G_bPa4', '2025-10-05 18:55:27.255841'),
('cpod71zpjs5ej1hy1k1tb418uj4smvgd', '.eJxVjEEOwiAQRe_C2hAZaC1duvcMZGAGixpoSptojHe3TbrQ7X_vv7dwuMyDWypPLpHohRKH381juHPeAN0wX4sMJc9T8nJT5E6rvBTix3l3_wID1mF9g_UUyEfEFpgAGtYtQzwpbS0DaG-6jm00iMajiaBVQxZWyXam0Sps0cq1ppIdP8c0vUR__HwBrYA_RA:1v0OS9:a397owxFTJUOnXUZHnQDACiHBw0kSNVcPuqQr25POgw', '2025-10-05 18:06:25.149621'),
('m9csmk4ks618ztrkg5lxopxkgdglzd9i', '.eJxVjEEOwiAQRe_C2hAZaC1duvcMZGAGixpoSptojHe3TbrQ7X_vv7dwuMyDWypPLpHohRKH381juHPeAN0wX4sMJc9T8nJT5E6rvBTix3l3_wID1mF9g_UUyEfEFpgAGtYtQzwpbS0DaG-6jm00iMajiaBVQxZWyXam0Sps0cq1ppIdP8c0vUR__HwBrYA_RA:1v0PHx:PSKCR4nPMb1GNCwWZc-J-bmAqC_I68Ght00yoNdCdm0', '2025-10-05 18:59:57.322245'),
('smlts0jdma06d21ju323lqj7j7t879kk', '.eJxVjDkOwjAUBe_iGlmY5HuhpM8Zor8ZB5AjZakQdyeRUkD7Zua9TY_rUvp11qkfxFwNmNPvRshPrTuQB9b7aHmsyzSQ3RV70Nl2o-jrdrh_BwXnstUIoc0uAQu6rBxFgVnRe6CLqCdOdKbQEGxOyi1yyLlxMYCCV4nJfL4cUTkS:1v0OMz:mz3iPMYASLy-8SlAYAZGohWvMqdjog7xky20dockDUA', '2025-10-05 18:01:05.966410'),
('tnajkt0n2u1cnqag5t8y3puopy575a2f', '.eJxVjEEOgjAQRe_StWlgoC1l6d4zNNPOIFXTEgqJxnh3xbDQ7X_vv6dwuC6jWwvPLpLohRaH381juHLaAF0wnbMMOS1z9HJT5E6LPGXi23F3_wIjlvHzRsM1BCCkFjlYBN9pxQM2DQwwWG2MthpbUoZBKzJBQQesK9uYykP9jRYuJebk-D7F-SH66vUGp-c_HA:1v0Ovu:8EwnK-f-ktKyi_DT3b3amP520JyHjm2WpN9nIAHUYAw', '2025-10-05 18:37:10.206055'),
('uwlrdgq4y82knds81c46l26p8u4laxb5', '.eJxVjEEOwiAQRe_C2hAZaC1duvcMZGAGixpoSptojHe3TbrQ7X_vv7dwuMyDWypPLpHohRKH381juHPeAN0wX4sMJc9T8nJT5E6rvBTix3l3_wID1mF9g_UUyEfEFpgAGtYtQzwpbS0DaG-6jm00iMajiaBVQxZWyXam0Sps0cq1ppIdP8c0vUR__HwBrYA_RA:1v0YJ2:xYxQJp_4AIGrITCD1DmKFl_DqGLQP9V3VuM9k_dSFBw', '2025-10-06 04:37:40.046906'),
('wo011n2yu60jjk6lojtz4luvv4cnn83q', '.eJxVjEEOwiAQRe_C2hAYiwMu3XsGMjOAVA1NSrsy3l2bdKHb_977LxVpXWpce57jmNRZoTr8bkzyyG0D6U7tNmmZ2jKPrDdF77Tr65Ty87K7fweVev3WBUECgQhCAhcQPB4dsx8wWOtYKKHYkosrwTt_KsBiwIRg7OCREqn3B-G_N7s:1v0kSb:o0JOR0kAT1DFIu0l86Od6c479BUd-uRZg9gTHK0nGWg', '2025-10-06 17:36:21.000017');

-- --------------------------------------------------------

--
-- Table structure for table `medications_medication`
--

CREATE TABLE `medications_medication` (
  `id` bigint(20) NOT NULL,
  `name` varchar(200) NOT NULL,
  `generic_name` varchar(200) NOT NULL,
  `dosage` varchar(100) NOT NULL,
  `unit` varchar(20) NOT NULL,
  `frequency` varchar(20) NOT NULL,
  `instructions` longtext NOT NULL,
  `side_effects` longtext NOT NULL,
  `contraindications` longtext NOT NULL,
  `is_active` tinyint(1) NOT NULL,
  `created_at` datetime(6) NOT NULL,
  `updated_at` datetime(6) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Table structure for table `medications_medicationcompartment`
--

CREATE TABLE `medications_medicationcompartment` (
  `id` bigint(20) NOT NULL,
  `compartment_id` varchar(20) NOT NULL,
  `compartment_type` varchar(20) NOT NULL,
  `is_available` tinyint(1) NOT NULL,
  `last_opened` datetime(6) DEFAULT NULL,
  `notes` longtext NOT NULL,
  `created_at` datetime(6) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Table structure for table `medications_medicationreminder`
--

CREATE TABLE `medications_medicationreminder` (
  `id` bigint(20) NOT NULL,
  `scheduled_time` datetime(6) NOT NULL,
  `taken_time` datetime(6) DEFAULT NULL,
  `is_taken` tinyint(1) NOT NULL,
  `is_skipped` tinyint(1) NOT NULL,
  `notes` longtext NOT NULL,
  `created_at` datetime(6) NOT NULL,
  `patient_medication_id` bigint(20) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Table structure for table `medications_patientmedication`
--

CREATE TABLE `medications_patientmedication` (
  `id` bigint(20) NOT NULL,
  `prescribed_by` varchar(200) NOT NULL,
  `start_date` date NOT NULL,
  `end_date` date DEFAULT NULL,
  `dosage` varchar(100) NOT NULL,
  `frequency` varchar(20) NOT NULL,
  `times_per_day` int(10) UNSIGNED NOT NULL CHECK (`times_per_day` >= 0),
  `specific_times` longtext CHARACTER SET utf8mb4 COLLATE utf8mb4_bin NOT NULL CHECK (json_valid(`specific_times`)),
  `instructions` longtext NOT NULL,
  `is_active` tinyint(1) NOT NULL,
  `created_at` datetime(6) NOT NULL,
  `updated_at` datetime(6) NOT NULL,
  `medication_id` bigint(20) NOT NULL,
  `patient_id` bigint(20) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Table structure for table `patients_caregiver`
--

CREATE TABLE `patients_caregiver` (
  `id` bigint(20) NOT NULL,
  `first_name` varchar(100) NOT NULL,
  `last_name` varchar(100) NOT NULL,
  `phone` varchar(15) NOT NULL,
  `email` varchar(254) NOT NULL,
  `relationship` varchar(50) NOT NULL,
  `is_primary` tinyint(1) NOT NULL,
  `created_at` datetime(6) NOT NULL,
  `updated_at` datetime(6) NOT NULL,
  `user_id` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Table structure for table `patients_patient`
--

CREATE TABLE `patients_patient` (
  `id` bigint(20) NOT NULL,
  `patient_id` varchar(20) NOT NULL,
  `first_name` varchar(100) NOT NULL,
  `last_name` varchar(100) NOT NULL,
  `date_of_birth` date NOT NULL,
  `gender` varchar(1) NOT NULL,
  `phone` varchar(15) NOT NULL,
  `address` longtext NOT NULL,
  `emergency_contact` varchar(100) NOT NULL,
  `emergency_phone` varchar(15) NOT NULL,
  `medical_conditions` longtext NOT NULL,
  `allergies` longtext NOT NULL,
  `blood_type` varchar(10) NOT NULL,
  `created_at` datetime(6) NOT NULL,
  `updated_at` datetime(6) NOT NULL,
  `is_active` tinyint(1) NOT NULL,
  `user_id` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `patients_patient`
--

INSERT INTO `patients_patient` (`id`, `patient_id`, `first_name`, `last_name`, `date_of_birth`, `gender`, `phone`, `address`, `emergency_contact`, `emergency_phone`, `medical_conditions`, `allergies`, `blood_type`, `created_at`, `updated_at`, `is_active`, `user_id`) VALUES
(1, 'PAT001', 'John', 'Doe', '1950-01-01', 'M', '', '', 'Jane Doe', '123-456-7890', 'Diabetes, Hypertension', 'None', 'O+', '2025-09-21 17:29:42.174414', '2025-09-21 17:29:42.174431', 1, 2),
(2, 'PAT0005', 'tanvir', 'rabby', '2025-09-04', 'M', '', '', 'tanvir rabby', 'Not provided', '', '', 'N/A', '2025-09-21 18:01:05.790358', '2025-09-21 18:01:05.790370', 1, 5),
(3, 'PAT0006', 'Md.Tanzamul', 'Azad', '2000-12-20', 'M', '01316022879', '', 'Md.Tanzamul Azad', '01316022879', '', '', 'N/A', '2025-09-21 18:08:03.474758', '2025-09-21 18:08:03.474769', 1, 6),
(4, 'PAT0007', 'Azfar', 'Labib', '1995-11-22', 'M', '01886996787', '', 'Azfar Labib', '01886996787', 'mentally unstable', 'Full of allergies ', 'A+', '2025-09-22 17:36:20.824353', '2025-09-22 17:38:49.935638', 1, 7);

-- --------------------------------------------------------

--
-- Table structure for table `patients_patientcaregiver`
--

CREATE TABLE `patients_patientcaregiver` (
  `id` bigint(20) NOT NULL,
  `assigned_at` datetime(6) NOT NULL,
  `is_emergency_contact` tinyint(1) NOT NULL,
  `caregiver_id` bigint(20) NOT NULL,
  `patient_id` bigint(20) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Table structure for table `sensors_alert`
--

CREATE TABLE `sensors_alert` (
  `id` bigint(20) NOT NULL,
  `alert_type` varchar(20) NOT NULL,
  `level` varchar(10) NOT NULL,
  `title` varchar(200) NOT NULL,
  `message` longtext NOT NULL,
  `is_read` tinyint(1) NOT NULL,
  `is_acknowledged` tinyint(1) NOT NULL,
  `created_at` datetime(6) NOT NULL,
  `acknowledged_at` datetime(6) DEFAULT NULL,
  `acknowledged_by` varchar(100) NOT NULL,
  `patient_id` bigint(20) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `sensors_alert`
--

INSERT INTO `sensors_alert` (`id`, `alert_type`, `level`, `title`, `message`, `is_read`, `is_acknowledged`, `created_at`, `acknowledged_at`, `acknowledged_by`, `patient_id`) VALUES
(1, 'VITAL', 'HIGH', 'Abnormal Temperature', 'Temperature reading: 37.3°C is outside normal range (36.1-37.2°C)', 0, 0, '2025-09-21 18:35:23.685834', NULL, '', 1);

-- --------------------------------------------------------

--
-- Table structure for table `sensors_sensorreading`
--

CREATE TABLE `sensors_sensorreading` (
  `id` bigint(20) NOT NULL,
  `value` double NOT NULL,
  `raw_value` double DEFAULT NULL,
  `timestamp` datetime(6) NOT NULL,
  `sensor_id` varchar(50) NOT NULL,
  `location` varchar(100) NOT NULL,
  `sensor_type_id` bigint(20) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Table structure for table `sensors_sensortype`
--

CREATE TABLE `sensors_sensortype` (
  `id` bigint(20) NOT NULL,
  `name` varchar(50) NOT NULL,
  `unit` varchar(20) NOT NULL,
  `min_value` double DEFAULT NULL,
  `max_value` double DEFAULT NULL,
  `warning_threshold` double DEFAULT NULL,
  `danger_threshold` double DEFAULT NULL,
  `is_active` tinyint(1) NOT NULL,
  `created_at` datetime(6) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Table structure for table `sensors_vitalreading`
--

CREATE TABLE `sensors_vitalreading` (
  `id` bigint(20) NOT NULL,
  `temperature` double DEFAULT NULL,
  `pulse_rate` int(11) DEFAULT NULL,
  `blood_pressure_systolic` int(11) DEFAULT NULL,
  `blood_pressure_diastolic` int(11) DEFAULT NULL,
  `oxygen_saturation` double DEFAULT NULL,
  `timestamp` datetime(6) NOT NULL,
  `notes` longtext NOT NULL,
  `is_manual` tinyint(1) NOT NULL,
  `patient_id` bigint(20) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `sensors_vitalreading`
--

INSERT INTO `sensors_vitalreading` (`id`, `temperature`, `pulse_rate`, `blood_pressure_systolic`, `blood_pressure_diastolic`, `oxygen_saturation`, `timestamp`, `notes`, `is_manual`, `patient_id`) VALUES
(1, 36.6, 96, 123, 87, 99.8, '2025-09-21 17:32:05.046704', '', 0, 1),
(2, 36.5, 78, 138, 90, 98.2, '2025-09-21 18:21:16.021961', '', 0, 1),
(3, 36.2, 86, 120, 79, 96.2, '2025-09-21 18:22:17.483526', '', 0, 1),
(4, 36.7, 87, 140, 82, 96.6, '2025-09-21 18:22:20.524946', '', 0, 1),
(5, 37, 83, 134, 89, 98.2, '2025-09-21 18:22:23.549862', '', 0, 1);

--
-- Indexes for dumped tables
--

--
-- Indexes for table `alerts_alertlog`
--
ALTER TABLE `alerts_alertlog`
  ADD PRIMARY KEY (`id`),
  ADD KEY `alerts_alertlog_alert_id_dd699721_fk_alerts_emergencyalert_id` (`alert_id`);

--
-- Indexes for table `alerts_emergencyalert`
--
ALTER TABLE `alerts_emergencyalert`
  ADD PRIMARY KEY (`id`),
  ADD KEY `alerts_emergencyalert_patient_id_596c5e60_fk_patients_patient_id` (`patient_id`);

--
-- Indexes for table `alerts_notificationsettings`
--
ALTER TABLE `alerts_notificationsettings`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `alerts_notificationsetti_patient_id_notification__51785946_uniq` (`patient_id`,`notification_type`,`contact_info`);

--
-- Indexes for table `auth_group`
--
ALTER TABLE `auth_group`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `name` (`name`);

--
-- Indexes for table `auth_group_permissions`
--
ALTER TABLE `auth_group_permissions`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `auth_group_permissions_group_id_permission_id_0cd325b0_uniq` (`group_id`,`permission_id`),
  ADD KEY `auth_group_permissio_permission_id_84c5c92e_fk_auth_perm` (`permission_id`);

--
-- Indexes for table `auth_permission`
--
ALTER TABLE `auth_permission`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `auth_permission_content_type_id_codename_01ab375a_uniq` (`content_type_id`,`codename`);

--
-- Indexes for table `auth_user`
--
ALTER TABLE `auth_user`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `username` (`username`);

--
-- Indexes for table `auth_user_groups`
--
ALTER TABLE `auth_user_groups`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `auth_user_groups_user_id_group_id_94350c0c_uniq` (`user_id`,`group_id`),
  ADD KEY `auth_user_groups_group_id_97559544_fk_auth_group_id` (`group_id`);

--
-- Indexes for table `auth_user_user_permissions`
--
ALTER TABLE `auth_user_user_permissions`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `auth_user_user_permissions_user_id_permission_id_14a6b632_uniq` (`user_id`,`permission_id`),
  ADD KEY `auth_user_user_permi_permission_id_1fbb5f2c_fk_auth_perm` (`permission_id`);

--
-- Indexes for table `dashboard_dashboardsettings`
--
ALTER TABLE `dashboard_dashboardsettings`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `patient_id` (`patient_id`);

--
-- Indexes for table `dashboard_healthlog`
--
ALTER TABLE `dashboard_healthlog`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `dashboard_healthlog_patient_id_date_period_077a0509_uniq` (`patient_id`,`date`,`period`);

--
-- Indexes for table `django_admin_log`
--
ALTER TABLE `django_admin_log`
  ADD PRIMARY KEY (`id`),
  ADD KEY `django_admin_log_content_type_id_c4bce8eb_fk_django_co` (`content_type_id`),
  ADD KEY `django_admin_log_user_id_c564eba6_fk_auth_user_id` (`user_id`);

--
-- Indexes for table `django_content_type`
--
ALTER TABLE `django_content_type`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `django_content_type_app_label_model_76bd3d3b_uniq` (`app_label`,`model`);

--
-- Indexes for table `django_migrations`
--
ALTER TABLE `django_migrations`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `django_session`
--
ALTER TABLE `django_session`
  ADD PRIMARY KEY (`session_key`),
  ADD KEY `django_session_expire_date_a5c62663` (`expire_date`);

--
-- Indexes for table `medications_medication`
--
ALTER TABLE `medications_medication`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `medications_medicationcompartment`
--
ALTER TABLE `medications_medicationcompartment`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `compartment_id` (`compartment_id`);

--
-- Indexes for table `medications_medicationreminder`
--
ALTER TABLE `medications_medicationreminder`
  ADD PRIMARY KEY (`id`),
  ADD KEY `medications_medicati_patient_medication_i_8c078c2c_fk_medicatio` (`patient_medication_id`);

--
-- Indexes for table `medications_patientmedication`
--
ALTER TABLE `medications_patientmedication`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `medications_patientmedic_patient_id_medication_id_606bfe7f_uniq` (`patient_id`,`medication_id`),
  ADD KEY `medications_patientm_medication_id_198e1736_fk_medicatio` (`medication_id`);

--
-- Indexes for table `patients_caregiver`
--
ALTER TABLE `patients_caregiver`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `user_id` (`user_id`);

--
-- Indexes for table `patients_patient`
--
ALTER TABLE `patients_patient`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `patient_id` (`patient_id`),
  ADD UNIQUE KEY `user_id` (`user_id`);

--
-- Indexes for table `patients_patientcaregiver`
--
ALTER TABLE `patients_patientcaregiver`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `patients_patientcaregiver_patient_id_caregiver_id_124101fb_uniq` (`patient_id`,`caregiver_id`),
  ADD KEY `patients_patientcare_caregiver_id_6f7ba56a_fk_patients_` (`caregiver_id`);

--
-- Indexes for table `sensors_alert`
--
ALTER TABLE `sensors_alert`
  ADD PRIMARY KEY (`id`),
  ADD KEY `sensors_alert_patient_id_91ef2675_fk_patients_patient_id` (`patient_id`);

--
-- Indexes for table `sensors_sensorreading`
--
ALTER TABLE `sensors_sensorreading`
  ADD PRIMARY KEY (`id`),
  ADD KEY `sensors_sensorreadin_sensor_type_id_2bf95c0e_fk_sensors_s` (`sensor_type_id`);

--
-- Indexes for table `sensors_sensortype`
--
ALTER TABLE `sensors_sensortype`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `name` (`name`);

--
-- Indexes for table `sensors_vitalreading`
--
ALTER TABLE `sensors_vitalreading`
  ADD PRIMARY KEY (`id`),
  ADD KEY `sensors_vitalreading_patient_id_cf9e2876_fk_patients_patient_id` (`patient_id`);

--
-- AUTO_INCREMENT for dumped tables
--

--
-- AUTO_INCREMENT for table `alerts_alertlog`
--
ALTER TABLE `alerts_alertlog`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=2;

--
-- AUTO_INCREMENT for table `alerts_emergencyalert`
--
ALTER TABLE `alerts_emergencyalert`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=2;

--
-- AUTO_INCREMENT for table `alerts_notificationsettings`
--
ALTER TABLE `alerts_notificationsettings`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `auth_group`
--
ALTER TABLE `auth_group`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `auth_group_permissions`
--
ALTER TABLE `auth_group_permissions`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `auth_permission`
--
ALTER TABLE `auth_permission`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=89;

--
-- AUTO_INCREMENT for table `auth_user`
--
ALTER TABLE `auth_user`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=8;

--
-- AUTO_INCREMENT for table `auth_user_groups`
--
ALTER TABLE `auth_user_groups`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `auth_user_user_permissions`
--
ALTER TABLE `auth_user_user_permissions`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `dashboard_dashboardsettings`
--
ALTER TABLE `dashboard_dashboardsettings`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `dashboard_healthlog`
--
ALTER TABLE `dashboard_healthlog`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `django_admin_log`
--
ALTER TABLE `django_admin_log`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `django_content_type`
--
ALTER TABLE `django_content_type`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=23;

--
-- AUTO_INCREMENT for table `django_migrations`
--
ALTER TABLE `django_migrations`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=25;

--
-- AUTO_INCREMENT for table `medications_medication`
--
ALTER TABLE `medications_medication`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `medications_medicationcompartment`
--
ALTER TABLE `medications_medicationcompartment`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `medications_medicationreminder`
--
ALTER TABLE `medications_medicationreminder`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `medications_patientmedication`
--
ALTER TABLE `medications_patientmedication`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `patients_caregiver`
--
ALTER TABLE `patients_caregiver`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `patients_patient`
--
ALTER TABLE `patients_patient`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=5;

--
-- AUTO_INCREMENT for table `patients_patientcaregiver`
--
ALTER TABLE `patients_patientcaregiver`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `sensors_alert`
--
ALTER TABLE `sensors_alert`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=2;

--
-- AUTO_INCREMENT for table `sensors_sensorreading`
--
ALTER TABLE `sensors_sensorreading`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `sensors_sensortype`
--
ALTER TABLE `sensors_sensortype`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `sensors_vitalreading`
--
ALTER TABLE `sensors_vitalreading`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=8;

--
-- Constraints for dumped tables
--

--
-- Constraints for table `alerts_alertlog`
--
ALTER TABLE `alerts_alertlog`
  ADD CONSTRAINT `alerts_alertlog_alert_id_dd699721_fk_alerts_emergencyalert_id` FOREIGN KEY (`alert_id`) REFERENCES `alerts_emergencyalert` (`id`);

--
-- Constraints for table `alerts_emergencyalert`
--
ALTER TABLE `alerts_emergencyalert`
  ADD CONSTRAINT `alerts_emergencyalert_patient_id_596c5e60_fk_patients_patient_id` FOREIGN KEY (`patient_id`) REFERENCES `patients_patient` (`id`);

--
-- Constraints for table `alerts_notificationsettings`
--
ALTER TABLE `alerts_notificationsettings`
  ADD CONSTRAINT `alerts_notifications_patient_id_8423d57b_fk_patients_` FOREIGN KEY (`patient_id`) REFERENCES `patients_patient` (`id`);

--
-- Constraints for table `auth_group_permissions`
--
ALTER TABLE `auth_group_permissions`
  ADD CONSTRAINT `auth_group_permissio_permission_id_84c5c92e_fk_auth_perm` FOREIGN KEY (`permission_id`) REFERENCES `auth_permission` (`id`),
  ADD CONSTRAINT `auth_group_permissions_group_id_b120cbf9_fk_auth_group_id` FOREIGN KEY (`group_id`) REFERENCES `auth_group` (`id`);

--
-- Constraints for table `auth_permission`
--
ALTER TABLE `auth_permission`
  ADD CONSTRAINT `auth_permission_content_type_id_2f476e4b_fk_django_co` FOREIGN KEY (`content_type_id`) REFERENCES `django_content_type` (`id`);

--
-- Constraints for table `auth_user_groups`
--
ALTER TABLE `auth_user_groups`
  ADD CONSTRAINT `auth_user_groups_group_id_97559544_fk_auth_group_id` FOREIGN KEY (`group_id`) REFERENCES `auth_group` (`id`),
  ADD CONSTRAINT `auth_user_groups_user_id_6a12ed8b_fk_auth_user_id` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`);

--
-- Constraints for table `auth_user_user_permissions`
--
ALTER TABLE `auth_user_user_permissions`
  ADD CONSTRAINT `auth_user_user_permi_permission_id_1fbb5f2c_fk_auth_perm` FOREIGN KEY (`permission_id`) REFERENCES `auth_permission` (`id`),
  ADD CONSTRAINT `auth_user_user_permissions_user_id_a95ead1b_fk_auth_user_id` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`);

--
-- Constraints for table `dashboard_dashboardsettings`
--
ALTER TABLE `dashboard_dashboardsettings`
  ADD CONSTRAINT `dashboard_dashboards_patient_id_2a28d342_fk_patients_` FOREIGN KEY (`patient_id`) REFERENCES `patients_patient` (`id`);

--
-- Constraints for table `dashboard_healthlog`
--
ALTER TABLE `dashboard_healthlog`
  ADD CONSTRAINT `dashboard_healthlog_patient_id_56286cb8_fk_patients_patient_id` FOREIGN KEY (`patient_id`) REFERENCES `patients_patient` (`id`);

--
-- Constraints for table `django_admin_log`
--
ALTER TABLE `django_admin_log`
  ADD CONSTRAINT `django_admin_log_content_type_id_c4bce8eb_fk_django_co` FOREIGN KEY (`content_type_id`) REFERENCES `django_content_type` (`id`),
  ADD CONSTRAINT `django_admin_log_user_id_c564eba6_fk_auth_user_id` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`);

--
-- Constraints for table `medications_medicationreminder`
--
ALTER TABLE `medications_medicationreminder`
  ADD CONSTRAINT `medications_medicati_patient_medication_i_8c078c2c_fk_medicatio` FOREIGN KEY (`patient_medication_id`) REFERENCES `medications_patientmedication` (`id`);

--
-- Constraints for table `medications_patientmedication`
--
ALTER TABLE `medications_patientmedication`
  ADD CONSTRAINT `medications_patientm_medication_id_198e1736_fk_medicatio` FOREIGN KEY (`medication_id`) REFERENCES `medications_medication` (`id`),
  ADD CONSTRAINT `medications_patientm_patient_id_f90ec6bc_fk_patients_` FOREIGN KEY (`patient_id`) REFERENCES `patients_patient` (`id`);

--
-- Constraints for table `patients_caregiver`
--
ALTER TABLE `patients_caregiver`
  ADD CONSTRAINT `patients_caregiver_user_id_f5f67b88_fk_auth_user_id` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`);

--
-- Constraints for table `patients_patient`
--
ALTER TABLE `patients_patient`
  ADD CONSTRAINT `patients_patient_user_id_b53513b7_fk_auth_user_id` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`);

--
-- Constraints for table `patients_patientcaregiver`
--
ALTER TABLE `patients_patientcaregiver`
  ADD CONSTRAINT `patients_patientcare_caregiver_id_6f7ba56a_fk_patients_` FOREIGN KEY (`caregiver_id`) REFERENCES `patients_caregiver` (`id`),
  ADD CONSTRAINT `patients_patientcare_patient_id_f899eb93_fk_patients_` FOREIGN KEY (`patient_id`) REFERENCES `patients_patient` (`id`);

--
-- Constraints for table `sensors_alert`
--
ALTER TABLE `sensors_alert`
  ADD CONSTRAINT `sensors_alert_patient_id_91ef2675_fk_patients_patient_id` FOREIGN KEY (`patient_id`) REFERENCES `patients_patient` (`id`);

--
-- Constraints for table `sensors_sensorreading`
--
ALTER TABLE `sensors_sensorreading`
  ADD CONSTRAINT `sensors_sensorreadin_sensor_type_id_2bf95c0e_fk_sensors_s` FOREIGN KEY (`sensor_type_id`) REFERENCES `sensors_sensortype` (`id`);

--
-- Constraints for table `sensors_vitalreading`
--
ALTER TABLE `sensors_vitalreading`
  ADD CONSTRAINT `sensors_vitalreading_patient_id_cf9e2876_fk_patients_patient_id` FOREIGN KEY (`patient_id`) REFERENCES `patients_patient` (`id`);
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;

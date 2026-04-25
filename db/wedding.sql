-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Host: 127.0.0.1
-- Generation Time: Apr 25, 2026 at 04:54 AM
-- Server version: 10.4.28-MariaDB
-- PHP Version: 8.2.4

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `wedding`
--

-- --------------------------------------------------------

--
-- Table structure for table `alembic_version`
--

CREATE TABLE `alembic_version` (
  `version_num` varchar(32) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `alembic_version`
--

INSERT INTO `alembic_version` (`version_num`) VALUES
('9d774f79827d');

-- --------------------------------------------------------

--
-- Table structure for table `bank`
--

CREATE TABLE `bank` (
  `id_bank` varchar(10) NOT NULL,
  `nama_bank` varchar(50) NOT NULL,
  `nomor_rekening` varchar(50) NOT NULL,
  `logo_bank` varchar(50) NOT NULL,
  `nama_pemilik` varchar(50) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `bank`
--

INSERT INTO `bank` (`id_bank`, `nama_bank`, `nomor_rekening`, `logo_bank`, `nama_pemilik`) VALUES
('B-01', 'BRI', '2245548963008', 'bank BRI.png', 'Zulaikha Hesty Rahmawati'),
('B-02', 'Permata Bank', '220101049635', 'permatabank.jpg', 'Della Fitriastuti');

-- --------------------------------------------------------

--
-- Table structure for table `galery`
--

CREATE TABLE `galery` (
  `id_foto` varchar(10) NOT NULL,
  `nama_foto` varchar(100) NOT NULL,
  `foto` varchar(200) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `galery`
--

INSERT INTO `galery` (`id_foto`, `nama_foto`, `foto`) VALUES
('F-02', 'Wedding Jawa', 'paket3.jpg'),
('F-03', 'Wedding Modern 1', 'paket2.png'),
('F-04', 'Bouket Flower 1', 'bg_login.jpg'),
('F-05', 'Minang Wedding ', 'paket4.jpg');

-- --------------------------------------------------------

--
-- Table structure for table `paket`
--

CREATE TABLE `paket` (
  `id_paket` varchar(10) NOT NULL,
  `nama` varchar(100) NOT NULL,
  `deskripsi` text NOT NULL,
  `harga` int(11) NOT NULL,
  `foto` varchar(200) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `paket`
--

INSERT INTO `paket` (`id_paket`, `nama`, `deskripsi`, `harga`, `foto`) VALUES
('P-01', 'Detail Paket Wedding Premium  “View Candi Prambanan”', 'Include :\r\n1. 2000 undangan\r\n2. Dekorasi\r\n3. Rias Paes Jogja + Baju Pengantin\r\n4. Photobooth\r\n5. Meja + Kursi Ijab\r\n6. Foto dan Video include', 425000000, 'paket1.jpg'),
('P-02', 'Paket Wedding B Hotel Best Western Premier', 'Include :\r\n1. 1000 Undangan\r\n2. Dekorasi\r\n3. Rias Modern + Baju Pengantin\r\n4. Rias Orang Tua + Baju \r\n5. Catering 800 porsi\r\n6. Meja + Kursi Ijab\r\n7. Foto dan Video include', 250000000, 'paket2.png'),
('P-03', 'Paket Wedding C Hotel Mercure Alam Sutera', 'Include :\r\n1. Dekorasi\r\n2. Rias Paes Solo + Baju Pengantin\r\n3. Rias Orang Tua + Baju \r\n4. Catering 500 porsi\r\n5. Meja + Kursi Ijab\r\n6. Foto dan Video include', 150000000, 'paket3.jpg'),
('P-04', 'Paket Minang Wedding Culture', 'Include :\r\n1. 500 Undangan\r\n2. Dekorasi\r\n3. Rias Adat Minang + Baju Pengantin\r\n4. Rias Orang Tua & Among Tamu \r\n5. Catering \r\n6. Meja + Kursi Ijab\r\n7. Foto dan Video include', 100000000, 'paket4.jpg');

-- --------------------------------------------------------

--
-- Table structure for table `pemesanan`
--

CREATE TABLE `pemesanan` (
  `id` int(11) NOT NULL,
  `nama` varchar(100) NOT NULL,
  `alamat` varchar(200) NOT NULL,
  `telepon` varchar(20) NOT NULL,
  `tanggal_acara` date NOT NULL,
  `tanggal_booking` date NOT NULL,
  `note` text DEFAULT NULL,
  `paket` varchar(100) NOT NULL,
  `harga` int(11) NOT NULL,
  `bukti_tf` varchar(50) DEFAULT NULL,
  `payment` varchar(50) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `pemesanan`
--

INSERT INTO `pemesanan` (`id`, `nama`, `alamat`, `telepon`, `tanggal_acara`, `tanggal_booking`, `note`, `paket`, `harga`, `bukti_tf`, `payment`) VALUES
(23, 'Saya', 'Pedan', '01245785412365', '2024-11-30', '2024-11-05', 'None', 'P-03', 435000000, 'bank BRI.png', 'B-01'),
(24, 'Saya', 'Pedan', '01245785412365', '2024-11-30', '2024-11-05', 'None', 'P-03', 435000000, 'bank BRI.png', 'B-01'),
(25, 'Sella', 'Boyolali', '0874596124563', '2024-11-22', '2024-11-05', 'Nope', 'P-01', 435000000, 'bank BRI.png', 'B-01'),
(26, 'Della Fitria', 'Karangtalun , Karangdowo , Klaten', '087862614562', '2024-11-10', '2024-11-05', 'SEGERA KONFIRM WA', 'P-02', 250000000, 'bank BRI.png', 'B-01'),
(27, 'Della Fitria', 'Karangtalun , Karangdowo , Klaten', '087862614562', '2024-12-04', '2024-11-05', '', 'P-01', 435000000, 'bank BRI.png', 'B-01'),
(28, 'Della Fitria', 'Karangtalun , Karangdowo , Klaten', '087862614562', '2024-12-04', '2024-11-05', '', 'P-01', 435000000, 'bank BRI.png', 'B-01'),
(29, 'Della Fitria', 'Karangtalun , Karangdowo , Klaten', '087862614562', '2024-12-04', '2024-11-05', '', 'P-01', 435000000, 'bank BRI.png', 'B-01'),
(30, 'Della Fitria', 'Karangtalun , Karangdowo , Klaten', '087862614562', '2024-12-04', '2024-11-05', '', 'P-01', 435000000, 'bank BRI.png', 'B-01'),
(31, 'Della Fitria', 'Karangtalun , Karangdowo , Klaten', '087862614562', '2024-12-04', '2024-11-05', '', 'P-01', 435000000, 'bank BRI.png', 'B-01'),
(32, 'Della Fitria', 'Karangtalun , Karangdowo , Klaten', '087862614562', '2024-12-04', '2024-11-05', '', 'P-01', 435000000, 'bank BRI.png', 'B-01'),
(33, 'Della Fitria', 'Karangtalun , Karangdowo , Klaten', '087862614562', '2024-12-04', '2024-11-05', '', 'P-01', 435000000, 'bank BRI.png', 'B-01'),
(34, 'Della Fitria', 'Karangtalun , Karangdowo , Klaten', '087862614562', '2024-12-04', '2024-11-05', '', 'P-01', 435000000, 'bank BRI.png', 'B-01'),
(35, 'Della Fitria', 'Karangtalun , Karangdowo , Klaten', '087862614562', '2024-12-04', '2024-11-05', '', 'P-01', 435000000, 'bank BRI.png', 'B-01'),
(36, 'Della Fitria', 'Karangtalun , Karangdowo , Klaten', '087862614562', '2024-12-04', '2024-11-05', '', 'P-01', 435000000, 'bank BRI.png', 'B-01'),
(37, 'Della Fitria', 'Karangtalun , Karangdowo , Klaten', '087862614562', '2024-12-04', '2024-11-05', '', 'P-01', 435000000, 'bank BRI.png', 'B-01'),
(38, 'Della Fitria', 'Karangtalun , Karangdowo , Klaten', '087862614562', '2024-12-04', '2024-11-05', '', 'P-01', 435000000, 'bank BRI.png', 'B-01'),
(39, 'Della Fitria', 'Karangtalun , Karangdowo , Klaten', '087862614562', '2024-12-04', '2024-11-05', '', 'P-01', 435000000, 'bank BRI.png', 'B-01'),
(40, 'Della Fitria', 'Karangtalun , Karangdowo , Klaten', '087862614562', '2024-12-04', '2024-11-05', '', 'P-01', 435000000, 'bank BRI.png', 'B-01'),
(41, 'Della Fitria', 'Karangtalun , Karangdowo , Klaten', '087862614562', '2024-12-04', '2024-11-05', '', 'P-01', 435000000, 'bank BRI.png', 'B-01'),
(42, 'Lee Zii Jia', 'Karangtalun , Karangdowo , Klaten', '087862614562', '2024-11-15', '2024-11-06', '', 'P-03', 150000000, 'bukti_tf1.jpg', 'B-01'),
(43, 'Nathan Tjoe A Oen', 'Semarang , Jawa Tengah', '087862614984', '2024-11-30', '2024-11-06', '', 'P-04', 100000000, 'bukti_tf1.jpg', 'B-02'),
(44, 'Dia', 'Karangdowo , Klaten', '087854129657', '2024-11-30', '2024-11-06', 'Tidak Ada', 'P-02', 250000000, 'bukti_tf1.jpg', 'B-02'),
(45, 'Stevia Indah Sari', 'Karanganyar , Jawa Tengah , Indonesia', '02456311478252', '2024-11-14', '2024-11-08', '', 'P-03', 150000000, 'bukti_tf1.jpg', 'B-01'),
(46, 'jhsdshbk', 'sjdhednd', '35995852155', '2024-11-22', '2024-11-08', '', 'P-01', 425000000, 'bukti_tf1.jpg', 'B-01'),
(47, 'sbhhges', 'dnbdd', '1555232656', '2024-11-22', '2024-11-29', '', 'P-03', 150000000, 'bukti_tf1.jpg', 'B-01'),
(48, 'Mees', 'Semarang , Jawa Tengah', '087862614984', '2024-11-30', '2024-11-11', 'Tidak Ada', 'P-03', 150000000, 'bukti_tf1.jpg', 'B-01'),
(49, 'herapi', 'gayam', '0087658909755568', '2026-04-30', '2026-04-23', '', 'P-01', 425000000, 'Screenshot 2026-03-25 085149.png', 'B-01'),
(50, 'ayu', 'surakarta', '021246369469', '2026-12-02', '2025-10-11', 'tidak ada', 'P-04', 100000000, 'bukti_tf1.jpg', 'B-03');

-- --------------------------------------------------------

--
-- Table structure for table `user`
--

CREATE TABLE `user` (
  `id` bigint(20) NOT NULL,
  `name` varchar(250) NOT NULL,
  `email` varchar(50) NOT NULL,
  `password` varchar(250) NOT NULL,
  `role` enum('admin','user') NOT NULL,
  `created_at` datetime DEFAULT NULL,
  `updated_at` datetime DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `user`
--

INSERT INTO `user` (`id`, `name`, `email`, `password`, `role`, `created_at`, `updated_at`) VALUES
(1, 'Lee Zii Jia', 'lzj@gmail.com', '4cda2f9979855e12122aad6c50a28a5e', 'user', '2024-10-30 09:33:39', '2024-10-30 09:33:39'),
(2, 'della', 'della123.ds57@gmail.com', 'scrypt:32768:8:1$I5CNFrUYXSoPl6jO$794b1523a75924325226f49c5ea9e4551d12e2121830a7d4cb58fb9a178bd3101eadf3e097357f4e3a175d02a8beaf6fb0bf7c034e2156abf8f160ec59b88bdb', 'user', '2024-10-30 09:35:06', '2024-10-30 09:35:06'),
(4, 'hesty', 'hesty@gmail.com', 'scrypt:32768:8:1$9hqUmPdxP6xZpfnZ$cae1d57e8147ad5aeb5da682e9c12d44056377be4962446c44fde6b143140e0251396ebc015b6241ece36694e911d5b93159d0315ce63acbfe52909d3040ea76', 'user', '2024-10-31 03:54:14', '2024-10-31 03:54:14'),
(5, 'nathan', 'nathan@gmail.com', 'f865b53623b121fd34ee5426c792e5c33af8c227', 'admin', '2024-10-31 05:32:16', '2024-10-31 05:32:16'),
(6, 'sella', 'sella@gmail.com', 'scrypt:32768:8:1$hGOlO26bWtQ3JbIv$9f146a7a35e77de08436fd8aced6197d43e962bd8a4d5a8e715e7cc41b4eaab0abab0b137c9c6732383d1ec98b0908828b0764e0e6f1acc3e4d482ad4fee2f2a', 'user', '2024-10-31 06:18:08', '2024-10-31 06:18:08'),
(7, 'rara', 'rara@gmail.com', 'scrypt:32768:8:1$AHHNRw0iT41KJYD4$14e54107f8c6f30a4b0bce990de8d18fcf3d0649746710c9e3150e2d523d601ef27cee8de6ce3ef913504a73022f68a199d0df57de6466a34a7f3a3f8eac34a4', 'admin', '2024-11-03 03:41:58', '2024-11-03 03:41:58'),
(8, 'Piw', 'piw@gmail.com', 'scrypt:32768:8:1$v9CFp1XBOlYsrYOr$3e65a072d98035e8ca010350f4077156004044575fe56108d0623e92d81bd5fda03e50156eb67a6363ab10eaad806b9b42d61c2f9dc38e215adf92339c7012a0', 'user', '2024-11-06 04:52:40', '2024-11-06 04:52:40'),
(9, 'Dia', 'dia@gmail.com', 'scrypt:32768:8:1$ssLP5kaMAUJEkcLX$14c918aba21adce8af022bc7724428de27b07c0cff139c7e0b8c3a59ab2875419f8b262c111eb80d0c0251fb2d66ea367394b39bd8b88450672645dbdad581f5', 'user', '2024-11-06 05:33:13', '2024-11-06 05:33:13'),
(10, 'rpl', 'rpl@gmail.com', 'scrypt:32768:8:1$ET2NjQ1ZJCEbh8V5$48a25787a1e900bed3506f6ef18d56252aa3597abd62e8edbed6fc5f61675dd1fe4bc3de8ef4779dc6369d860d1883c00cadfeeda3626da9327a694bc788337f', 'user', '2024-11-08 04:39:43', '2024-11-08 04:39:43'),
(11, 'mees', 'mees@gmail.com', 'scrypt:32768:8:1$5Sqpe40AlMJnkHaS$5adebc6c08fac4702d537cf50ea303e44c10ef58626b125864195f1103a7031e83d7a0eceec9ef1c7b27ffc2f6f8141506cf5928e4573814c931e9bd0c2c4644', 'user', '2024-11-11 01:21:08', '2024-11-11 01:21:08'),
(12, 'abejia', 'abeejiaa@gmail.com', 'scrypt:32768:8:1$LJa8aagtldCWGyNc$c8f1b749fae23a3b308185d4b83db0a842274b1151fc645b941af00293af51ba46c1f4dcd61b79131e2dcd83d5b53d5633be408e9a33c9a49a0c26c4fafd619f', 'user', '2026-04-22 12:54:10', '2026-04-22 12:54:10'),
(15, 'hera', 'hera@gmail.com', '2d5bca71536ae2d29905e98dbedb932e', 'admin', NULL, NULL),
(18, 'Admin', 'admin@gmail.com', 'scrypt:32768:8:1$3ATGJu8MEUvQLLdo$0969db1b73fecb16d3b810b8aed2cd805da25524d0cc2f789e72335a8824090e010eafcc76ff661e1a1dd0dbd61b835a3c1bbc7468640c51a8790557645a1b72', 'admin', '2026-04-23 04:47:54', '2026-04-23 04:47:54'),
(19, 'heravi', 'heravi@gmail.com', 'scrypt:32768:8:1$FyjJzU9VFIcpjYtk$fc241fdbfc9632efab6f190a98a05dc265da461199eb4821ec96d76f4eb9615ba8c3525309c4758d6e99566eea16ea311e98e612ee2fb48e15ba00c72af55e52', 'user', '2026-04-24 13:45:01', '2026-04-24 13:45:01');

--
-- Indexes for dumped tables
--

--
-- Indexes for table `alembic_version`
--
ALTER TABLE `alembic_version`
  ADD PRIMARY KEY (`version_num`);

--
-- Indexes for table `bank`
--
ALTER TABLE `bank`
  ADD PRIMARY KEY (`id_bank`);

--
-- Indexes for table `galery`
--
ALTER TABLE `galery`
  ADD PRIMARY KEY (`id_foto`);

--
-- Indexes for table `paket`
--
ALTER TABLE `paket`
  ADD PRIMARY KEY (`id_paket`);

--
-- Indexes for table `pemesanan`
--
ALTER TABLE `pemesanan`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `user`
--
ALTER TABLE `user`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `email` (`email`);

--
-- AUTO_INCREMENT for dumped tables
--

--
-- AUTO_INCREMENT for table `pemesanan`
--
ALTER TABLE `pemesanan`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=51;

--
-- AUTO_INCREMENT for table `user`
--
ALTER TABLE `user`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=20;
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;

-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Host: 127.0.0.1
-- Generation Time: Jul 20, 2026 at 09:26 AM
-- Server version: 10.4.32-MariaDB
-- PHP Version: 8.2.12

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `maaganga_db`
--

-- --------------------------------------------------------

--
-- Table structure for table `tblacademicyear`
--

CREATE TABLE `tblacademicyear` (
  `id` int(11) NOT NULL,
  `year_string` varchar(20) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `tblacademicyear`
--

INSERT INTO `tblacademicyear` (`id`, `year_string`) VALUES
(2, '2025-26'),
(1, '2026-27'),
(7, '2027-28'),
(8, '2028-29');

-- --------------------------------------------------------

--
-- Table structure for table `tbladmin`
--

CREATE TABLE `tbladmin` (
  `id` int(11) NOT NULL,
  `username` varchar(50) NOT NULL,
  `password` varchar(255) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `tbladmin`
--

INSERT INTO `tbladmin` (`id`, `username`, `password`) VALUES
(1, 'admin', 'scrypt:32768:8:1$pveL6f9y0yLoOgxS$8c23be7f12d2987c961225481fa15edf8c000b1b677ecb4936cfcbc49d88c5b2f9a346c35cc99f314dad53f520a137d2fd7a43b2e6a6974573871c42d6f19a71');

-- --------------------------------------------------------

--
-- Table structure for table `tblcourse`
--

CREATE TABLE `tblcourse` (
  `crs_id` int(11) NOT NULL,
  `crs_name` varchar(255) NOT NULL,
  `crs_type` varchar(100) NOT NULL,
  `crs_univerisity` varchar(255) NOT NULL,
  `duration` varchar(100) DEFAULT NULL,
  `mode` varchar(100) DEFAULT NULL,
  `eligibility` text DEFAULT NULL,
  `documents` text DEFAULT NULL,
  `syllabus_link` varchar(255) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `tblcourse`
--

INSERT INTO `tblcourse` (`crs_id`, `crs_name`, `crs_type`, `crs_univerisity`, `duration`, `mode`, `eligibility`, `documents`, `syllabus_link`) VALUES
(1, 'B.SC. Nursing', 'graduate course', ' Maharashtra University of Health Sciences, Nashik (MUHS)', '4 Years', 'fulltime', '10+2 class passed with Science (PCB) &amp; English Core/English\r\nElective with aggregate of 45% marks from recognized board under\r\nAISSCE/CBSE/ICSE/SSCE/HSCE or other equivalent Board.\r\n\r\n', 'Student shall be medically fit.\r\n\r\nStudents appearing in 10+2 examination in Science conducted by National Institute of Open School with 45% marks.\r\n\r\nMigration certificate in original\r\n\r\nIncome certificate (if applicable)\r\n\r\nIdentification Aadhar Card/Pan Card\r\n\r\nTransfer certificate / leaving certificate from the institution last attended (Original)\r\n\r\nDomicile certificate', ''),
(2, 'G.N.M. COURSE', 'Diploma course', 'University : Maharashtra University of Health Sciences, Nashik (MUHS)', '4 Years', 'fulltime', '10+2 class passed with Science (PCB) &amp; English Core/English\r\nElective with aggregate of 45% marks from recognized board under\r\nAISSCE/CBSE/ICSE/SSCE/HSCE or other equivalent Board.', 'Student shall be medically fit.\r\nStudents appearing in 10+2 examination in Science conducted by National Institute of Open School with 45% marks.\r\nMigration certificate in original\r\nIncome certificate (if applicable)\r\nIdentification Aadhar Card/Pan Card\r\nTransfer certificate / leaving certificate from the institution last attended (Original)\r\nDomicile certificate', 'ANNEXURE-_3.pdf');

-- --------------------------------------------------------

--
-- Table structure for table `tblfra`
--

CREATE TABLE `tblfra` (
  `fra_id` int(11) NOT NULL,
  `title` varchar(255) NOT NULL,
  `pdf_path` varchar(255) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `tblfra`
--

INSERT INTO `tblfra` (`fra_id`, `title`, `pdf_path`) VALUES
(2, 'new fees structure', 'FRA-FeeStructureforA.Y.2025-26.pdf'),
(3, 'fees structure for year 2025-26', 'FRA-FeeStructureforA.Y.2025-26.pdf');

-- --------------------------------------------------------

--
-- Table structure for table `tblgallery`
--

CREATE TABLE `tblgallery` (
  `gal_id` int(11) NOT NULL,
  `image_path` varchar(255) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Table structure for table `tblmandate`
--

CREATE TABLE `tblmandate` (
  `man_id` int(11) NOT NULL,
  `title` varchar(255) NOT NULL,
  `pdf_path` varchar(255) NOT NULL,
  `academic_year` varchar(20) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `tblmandate`
--

INSERT INTO `tblmandate` (`man_id`, `title`, `pdf_path`, `academic_year`) VALUES
(1, 'annexure 1', 'Annexture-4.pdf', '2026-27'),
(2, 'for 24 25', 'ANNEXURE-6.pdf', '2024-25'),
(3, 'annexure1annexure1annexure1annexure1annexure1annexure1annexure1annexure1annexure1annexure1annexure1annexure1annexure1', 'ANNEXURE-5.pdf', '2026-27');

-- --------------------------------------------------------

--
-- Table structure for table `tblslider`
--

CREATE TABLE `tblslider` (
  `slider_id` int(11) NOT NULL,
  `image_path` varchar(255) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `tblslider`
--

INSERT INTO `tblslider` (`slider_id`, `image_path`) VALUES
(1, '1.jpg'),
(2, '2.jpg'),
(3, '21.jpg');

--
-- Indexes for dumped tables
--

--
-- Indexes for table `tblacademicyear`
--
ALTER TABLE `tblacademicyear`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `year_string` (`year_string`);

--
-- Indexes for table `tbladmin`
--
ALTER TABLE `tbladmin`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `username` (`username`);

--
-- Indexes for table `tblcourse`
--
ALTER TABLE `tblcourse`
  ADD PRIMARY KEY (`crs_id`);

--
-- Indexes for table `tblfra`
--
ALTER TABLE `tblfra`
  ADD PRIMARY KEY (`fra_id`);

--
-- Indexes for table `tblgallery`
--
ALTER TABLE `tblgallery`
  ADD PRIMARY KEY (`gal_id`);

--
-- Indexes for table `tblmandate`
--
ALTER TABLE `tblmandate`
  ADD PRIMARY KEY (`man_id`);

--
-- Indexes for table `tblslider`
--
ALTER TABLE `tblslider`
  ADD PRIMARY KEY (`slider_id`);

--
-- AUTO_INCREMENT for dumped tables
--

--
-- AUTO_INCREMENT for table `tblacademicyear`
--
ALTER TABLE `tblacademicyear`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=9;

--
-- AUTO_INCREMENT for table `tbladmin`
--
ALTER TABLE `tbladmin`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=2;

--
-- AUTO_INCREMENT for table `tblcourse`
--
ALTER TABLE `tblcourse`
  MODIFY `crs_id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=3;

--
-- AUTO_INCREMENT for table `tblfra`
--
ALTER TABLE `tblfra`
  MODIFY `fra_id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=4;

--
-- AUTO_INCREMENT for table `tblgallery`
--
ALTER TABLE `tblgallery`
  MODIFY `gal_id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=17;

--
-- AUTO_INCREMENT for table `tblmandate`
--
ALTER TABLE `tblmandate`
  MODIFY `man_id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=4;

--
-- AUTO_INCREMENT for table `tblslider`
--
ALTER TABLE `tblslider`
  MODIFY `slider_id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=4;
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;

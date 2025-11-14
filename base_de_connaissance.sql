-- phpMyAdmin SQL Dump
-- version 4.7.0
-- https://www.phpmyadmin.net/
--
-- Host: 127.0.0.1
-- Generation Time: Apr 22, 2025 at 12:12 PM
-- Server version: 5.7.17
-- PHP Version: 5.6.30

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
SET AUTOCOMMIT = 0;
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `base_de_connaissance`
--

-- --------------------------------------------------------

--
-- Table structure for table `bf`
--

CREATE TABLE `bf` (
  `id` int(11) NOT NULL,
  `Nom_Fait` varchar(255) DEFAULT NULL
) ENGINE=MyISAM DEFAULT CHARSET=latin1;

--
-- Dumping data for table `bf`
--

INSERT INTO `bf` (`id`, `Nom_Fait`) VALUES
(466, 'T'),
(467, 'O');

-- --------------------------------------------------------

--
-- Table structure for table `br`
--

CREATE TABLE `br` (
  `id` int(11) NOT NULL,
  `Nom_R` varchar(10) NOT NULL,
  `Indice_R` int(11) DEFAULT NULL,
  `Priorite_R` int(11) NOT NULL,
  `Premise_R` text NOT NULL,
  `Action_R` varchar(10) NOT NULL
) ENGINE=MyISAM DEFAULT CHARSET=latin1;

--
-- Dumping data for table `br`
--

INSERT INTO `br` (`id`, `Nom_R`, `Indice_R`, `Priorite_R`, `Premise_R`, `Action_R`) VALUES
(33, 'R1', 1, 1, 'O,S,L', 'R'),
(34, 'R2', 2, 2, 'T,R', 'M'),
(35, 'R3', 3, 2, 'U,O', 'S'),
(36, 'R4', 4, 1, 'L,M,P', 'N'),
(37, 'R5', 5, 2, 'S,P', 'M'),
(38, 'R6', 6, 3, 'O', 'U'),
(39, 'R7', 7, 3, 'T', 'S'),
(40, 'R8', 8, 3, 'S', 'L'),
(41, 'R9', 9, 2, 'U,T', 'M'),
(42, 'R10', 10, 2, 'U,L', 'N');

--
-- Indexes for dumped tables
--

--
-- Indexes for table `bf`
--
ALTER TABLE `bf`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `Fait` (`Nom_Fait`);

--
-- Indexes for table `br`
--
ALTER TABLE `br`
  ADD PRIMARY KEY (`id`);

--
-- AUTO_INCREMENT for dumped tables
--

--
-- AUTO_INCREMENT for table `bf`
--
ALTER TABLE `bf`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=474;
--
-- AUTO_INCREMENT for table `br`
--
ALTER TABLE `br`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=43;COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;

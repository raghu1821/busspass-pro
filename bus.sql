-- 1. Route Table (Lookup table for bus paths and fares)
CREATE TABLE `route` (
  `route_id` INT NOT NULL AUTO_INCREMENT,
  `source` VARCHAR(100) DEFAULT NULL,
  `destination` VARCHAR(100) DEFAULT NULL,
  `base_fare` DECIMAL(10,2) DEFAULT NULL,
  PRIMARY KEY (`route_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 2. Passenger Table (Stores registered accounts and document status)
CREATE TABLE `passenger` (
  `passenger_id` INT NOT NULL AUTO_INCREMENT,
  `full_name` VARCHAR(100) NOT NULL,
  `email` VARCHAR(100) NOT NULL,
  `phone` VARCHAR(15) DEFAULT NULL,
  `address` TEXT,
  `category` ENUM('Student','Employee','Senior Citizen','General','Physically Challenged') NOT NULL,
  `password` VARCHAR(255) NOT NULL,
  `photo` LONGTEXT,              -- Base64 Profile image
  `doc_proof` LONGTEXT,          -- Base64 Document ID proof
  `doc_status` VARCHAR(20) DEFAULT 'Not Uploaded',
  PRIMARY KEY (`passenger_id`),
  UNIQUE KEY `email` (`email`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 3. Pass Application Table (Stores requests awaiting review)
CREATE TABLE `pass_application` (
  `passenger_id` INT NOT NULL,
  `application_id` INT NOT NULL AUTO_INCREMENT,
  `passenger_name` VARCHAR(100) DEFAULT NULL,
  `route_id` INT DEFAULT NULL,
  `pass_type` VARCHAR(50) DEFAULT NULL,
  `duration` INT DEFAULT NULL,
  `status` VARCHAR(50) DEFAULT NULL,
  `created_at` TIMESTAMP NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`application_id`),
  KEY `route_id` (`route_id`),
  CONSTRAINT `pass_application_ibfk_1` FOREIGN KEY (`route_id`) REFERENCES `route` (`route_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 4. Pass Table (Stores active/valid passes with QR Code references)
CREATE TABLE `pass` (
  `passenger_id` INT NOT NULL,
  `pass_id` INT NOT NULL AUTO_INCREMENT,
  `passenger_name` VARCHAR(100) DEFAULT NULL,
  `pass_type` VARCHAR(50) DEFAULT NULL,
  `valid_until` DATE DEFAULT NULL,
  `status` VARCHAR(50) DEFAULT NULL,
  `qr_code` LONGTEXT,            -- Base64/File QR code string
  PRIMARY KEY (`pass_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 5. Payment Table (Stores payment records for issued bus passes)
CREATE TABLE `payment` (
  `passenger_id` INT NOT NULL,
  `payment_id` INT NOT NULL AUTO_INCREMENT,
  `application_id` INT NOT NULL,
  `passenger_name` VARCHAR(255) NOT NULL,
  `amount` DECIMAL(10,2) NOT NULL,
  `payment_mode` ENUM('Online','UPI','Card','Cash') DEFAULT 'Online',
  `payment_date` TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  `transaction_ref` VARCHAR(100) DEFAULT NULL,
  PRIMARY KEY (`payment_id`),
  KEY `application_id` (`application_id`),
  CONSTRAINT `payment_ibfk_1` FOREIGN KEY (`application_id`) REFERENCES `pass_application` (`application_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 6. Admin Table (Stores backend administrator credentials)
CREATE TABLE `admin` (
  `admin_id` INT NOT NULL AUTO_INCREMENT,
  `username` VARCHAR(100) NOT NULL UNIQUE,
  `password` VARCHAR(255) NOT NULL,
  PRIMARY KEY (`admin_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- Create the first administrator separately using manage_admin.py.

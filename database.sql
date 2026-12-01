CREATE DATABASE IF NOT EXISTS business_crm CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
CREATE USER IF NOT EXISTS 'business_user'@'localhost' IDENTIFIED BY 'ReplaceWithYourOwnPassword!';
GRANT ALL PRIVILEGES ON business_crm.* TO 'business_user'@'localhost';

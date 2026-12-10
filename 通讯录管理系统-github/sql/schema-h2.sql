-- ============================================================
-- 备用脚本：H2 数据库 MySQL 兼容模式（无 MySQL 环境时验证用）
-- 连接串：jdbc:h2:mem:address_book;MODE=MySQL;DATABASE_TO_LOWER=TRUE;DB_CLOSE_DELAY=-1
-- 已去掉 H2 不支持的 ENGINE / COMMENT / ON UPDATE 子句
-- ============================================================

DROP TABLE IF EXISTS contact;
DROP TABLE IF EXISTS `user`;

CREATE TABLE `user` (
    id       INT          PRIMARY KEY AUTO_INCREMENT,
    username VARCHAR(32)  NOT NULL UNIQUE,
    password VARCHAR(64)  NOT NULL
);

CREATE TABLE contact (
    id          INT           PRIMARY KEY AUTO_INCREMENT,
    name        VARCHAR(32)   NOT NULL,
    phone       VARCHAR(20)   NOT NULL UNIQUE,
    address     VARCHAR(128)  DEFAULT NULL,
    email       VARCHAR(64)   DEFAULT NULL,
    group_name  VARCHAR(16)   DEFAULT '其他',
    remark      VARCHAR(255)  DEFAULT NULL,
    create_time DATETIME      NOT NULL DEFAULT CURRENT_TIMESTAMP,
    update_time DATETIME      NOT NULL DEFAULT CURRENT_TIMESTAMP
);

INSERT INTO `user`(username, password) VALUES('admin', '123456');

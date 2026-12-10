-- ============================================================
-- 通讯录管理系统  建库建表脚本（MySQL 5.7 / 8.0 通用）
-- 对应课程设计报告 第 3 章 数据库设计（表 3-1 / 表 3-2）
-- 执行：mysql -u root -p < sql/schema.sql
--       或在 Navicat / MySQL Workbench 中整体执行
-- ============================================================

CREATE DATABASE IF NOT EXISTS address_book DEFAULT CHARACTER SET utf8;
USE address_book;

-- 表 3-1  user（用户表）：登录验证使用
CREATE TABLE IF NOT EXISTS `user` (
    id       INT          PRIMARY KEY AUTO_INCREMENT COMMENT '用户编号',
    username VARCHAR(32)  NOT NULL UNIQUE           COMMENT '登录用户名',
    password VARCHAR(64)  NOT NULL                 COMMENT '登录密码'
) ENGINE=InnoDB DEFAULT CHARSET=utf8 COMMENT='用户表';

-- 表 3-2  contact（联系人表）
CREATE TABLE IF NOT EXISTS contact (
    id          INT           PRIMARY KEY AUTO_INCREMENT  COMMENT '联系人编号（修改时不可编辑）',
    name        VARCHAR(32)   NOT NULL                   COMMENT '姓名',
    phone       VARCHAR(20)   NOT NULL UNIQUE            COMMENT '电话号码（唯一，防重复录入）',
    address     VARCHAR(128)  DEFAULT NULL               COMMENT '地址',
    email       VARCHAR(64)   DEFAULT NULL               COMMENT '电子邮箱',
    group_name  VARCHAR(16)   DEFAULT '其他'             COMMENT '分组：家人/同学/同事/朋友/其他',
    remark      VARCHAR(255)  DEFAULT NULL               COMMENT '备注',
    create_time DATETIME      NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '录入时间',
    update_time DATETIME      NOT NULL DEFAULT CURRENT_TIMESTAMP
                ON UPDATE CURRENT_TIMESTAMP             COMMENT '最近修改时间'
) ENGINE=InnoDB DEFAULT CHARSET=utf8 COMMENT='联系人表';

-- 初始账户：admin / 123456（INSERT IGNORE 保证脚本可重复执行）
INSERT IGNORE INTO `user`(username, password) VALUES('admin', '123456');

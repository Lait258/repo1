# 通讯录管理系统

基于 **Java + Swing + MySQL** 的桌面通讯录管理系统，采用经典三层架构（DAO / Service / UI），可直接编译运行。

> 本仓库为「可运行」形式：包含已编译的字节码（`out/`）、数据库脚本（`sql/`）与 JDBC 驱动（`lib/`），未包含 Java 源码与便携版 JDK。下载后使用本机 JDK 17 即可运行。

## 功能一览

| 功能 | 说明 |
|------|------|
| 用户登录 | 校验用户名密码，错误会提示 |
| 联系人录入 | 新增联系人，自动校验姓名 / 电话 / 邮箱格式，号码查重 |
| 联系人查询 | 按姓名或电话进行模糊查询，也可显示全部 |
| 联系人排序 | 按姓名 / 电话 / 录入时间升序或降序排列 |
| 联系人修改 | 先查询定位，再修改字段（含修改密码） |
| 联系人删除 | 先查询定位，删除前二次确认 |

## 技术栈

- **语言**：Java 17
- **界面**：Swing
- **数据库**：MySQL 5.7 / 8.0（另附 H2 兼容模式脚本用于无 MySQL 环境验证）
- **JDBC 驱动**：`mysql-connector-j-8.4.0.jar`（MySQL 8.x）、`mysql-connector-java-5.1.49.jar`（MySQL 5.x）、`h2-2.2.224.jar`（H2）

## 目录结构

```
通讯录管理系统/
├── 启动系统.bat          ← 双击启动（Windows）
├── out/                  ← 已编译的程序类（com.addressbook.*）
├── lib/                  ← JDBC 驱动（MySQL 5.x / 8.x / H2）
├── config/               ← 数据库连接配置（db.properties）
├── sql/                  ← 建库建表脚本
│   ├── schema.sql        ← MySQL 建库建表（含初始账户 admin/123456）
│   └── schema-h2.sql     ← H2 兼容模式备用脚本
└── .gitignore
```

## 快速开始

### 1. 准备数据库

确保本机已安装并启动 MySQL（默认端口 3306）。执行建库建表脚本：

```bash
mysql -u root -p < sql/schema.sql
```

脚本会自动创建 `address_book` 数据库、`user` / `contact` 两张表，并写入初始账户。

### 2. 配置数据库连接

编辑 `config/db.properties`，按需修改连接信息：

```properties
db.driver=com.mysql.cj.jdbc.Driver
db.url=jdbc:mysql://127.0.0.1:3306/address_book?useUnicode=true&characterEncoding=utf8&useSSL=false&serverTimezone=Asia/Shanghai&allowPublicKeyRetrieval=true
db.user=root
db.password=123456
```

### 3. 启动程序

**Windows 双击运行**：双击 `启动系统.bat`。

**或手动命令行运行**：

```bash
java -Dfile.encoding=UTF-8 \
     -cp "out;config;lib/*" \
     com.addressbook.AddressBookApp
```

> 首次运行前请确认本机 JDK 版本为 17，并已将 JDK 的 `java` 命令加入系统 PATH。

## 登录信息

| 项 | 值 |
|----|----|
| 用户名 | admin |
| 密码 | 123456 |

## 无 MySQL 环境验证（可选）

可使用 H2 内存数据库（MySQL 兼容模式）快速验证，连接串如下：

```
jdbc:h2:mem:address_book;MODE=MySQL;DATABASE_TO_LOWER=TRUE;DB_CLOSE_DELAY=-1
```

并执行 `sql/schema-h2.sql` 完成建表。

## 说明

- 数据库连接信息集中存放于 `config/db.properties`，修改后重新运行即可，无需改动任何 Java 代码。
- 源码（`.java`）未包含在本仓库中；如需二次开发，可基于 `out/` 下的字节码反编译后扩展。

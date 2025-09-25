CREATE TABLE media_customer_reviews (
	review STRING, 
	`franchiseID` BIGINT, 
	review_date TIMESTAMP, 
	new_id INT
) USING DELTA
COMMENT '
The **Bakehouse Dataset** simulates a bakery franchise business and contains several key datasets for various analytical and AI-driven use cases. Please note that this sample dataset has been synthetically curated and is suitable for any Databricks workload.

Sample use cases for this dataset include:

* **Building Data Pipelines with Delta Live Tables**: Create automated, real-time data pipelines for efficient data ingestion, transformation, and management.
* **Performing Analytics with Databricks SQL**: Conduct powerful SQL-based analytics to uncover actionable insights from structured data, including sales trends and customer behavior.
* **Exploring AI and Machine Learning Capabilities**: Use the dataset to develop and train machine learning models, applying AI to forecast trends, optimize operations, and predict customer preferences.
'
TBLPROPERTIES('delta.feature.allowColumnDefaults' = 'enabled')



CREATE TABLE media_gold_reviews_chunked (
	`franchiseID` INT, 
	review_date TIMESTAMP, 
	chunked_text STRING, 
	chunk_id STRING, 
	review_uri STRING
) USING DELTA
COMMENT '
The **Bakehouse Dataset** simulates a bakery franchise business and contains several key datasets for various analytical and AI-driven use cases. Please note that this sample dataset has been synthetically curated and is suitable for any Databricks workload.

Sample use cases for this dataset include:

* **Building Data Pipelines with Delta Live Tables**: Create automated, real-time data pipelines for efficient data ingestion, transformation, and management.
* **Performing Analytics with Databricks SQL**: Conduct powerful SQL-based analytics to uncover actionable insights from structured data, including sales trends and customer behavior.
* **Exploring AI and Machine Learning Capabilities**: Use the dataset to develop and train machine learning models, applying AI to forecast trends, optimize operations, and predict customer preferences.
'
TBLPROPERTIES('delta.feature.allowColumnDefaults' = 'enabled')



CREATE TABLE sales_customers (
	`customerID` BIGINT, 
	first_name STRING, 
	last_name STRING, 
	email_address STRING, 
	phone_number STRING, 
	address STRING, 
	city STRING, 
	state STRING, 
	country STRING, 
	continent STRING, 
	postal_zip_code BIGINT, 
	gender STRING
) USING DELTA
COMMENT '
The **Bakehouse Dataset** simulates a bakery franchise business and contains several key datasets for various analytical and AI-driven use cases. Please note that this sample dataset has been synthetically curated and is suitable for any Databricks workload.

Sample use cases for this dataset include:

* **Building Data Pipelines with Delta Live Tables**: Create automated, real-time data pipelines for efficient data ingestion, transformation, and management.
* **Performing Analytics with Databricks SQL**: Conduct powerful SQL-based analytics to uncover actionable insights from structured data, including sales trends and customer behavior.
* **Exploring AI and Machine Learning Capabilities**: Use the dataset to develop and train machine learning models, applying AI to forecast trends, optimize operations, and predict customer preferences.
'
TBLPROPERTIES('delta.feature.allowColumnDefaults' = 'enabled')



CREATE TABLE sales_franchises (
	`franchiseID` BIGINT, 
	name STRING, 
	city STRING, 
	district STRING, 
	zipcode STRING, 
	country STRING, 
	size STRING, 
	longitude DOUBLE, 
	latitude DOUBLE, 
	`supplierID` BIGINT
) USING DELTA
COMMENT '
The **Bakehouse Dataset** simulates a bakery franchise business and contains several key datasets for various analytical and AI-driven use cases. Please note that this sample dataset has been synthetically curated and is suitable for any Databricks workload.

Sample use cases for this dataset include:

* **Building Data Pipelines with Delta Live Tables**: Create automated, real-time data pipelines for efficient data ingestion, transformation, and management.
* **Performing Analytics with Databricks SQL**: Conduct powerful SQL-based analytics to uncover actionable insights from structured data, including sales trends and customer behavior.
* **Exploring AI and Machine Learning Capabilities**: Use the dataset to develop and train machine learning models, applying AI to forecast trends, optimize operations, and predict customer preferences.
'
TBLPROPERTIES('delta.feature.allowColumnDefaults' = 'enabled')



CREATE TABLE sales_suppliers (
	`supplierID` BIGINT, 
	name STRING, 
	ingredient STRING, 
	continent STRING, 
	city STRING, 
	district STRING, 
	size STRING, 
	longitude DOUBLE, 
	latitude DOUBLE, 
	approved STRING
) USING DELTA
COMMENT '
The **Bakehouse Dataset** simulates a bakery franchise business and contains several key datasets for various analytical and AI-driven use cases. Please note that this sample dataset has been synthetically curated and is suitable for any Databricks workload.

Sample use cases for this dataset include:

* **Building Data Pipelines with Delta Live Tables**: Create automated, real-time data pipelines for efficient data ingestion, transformation, and management.
* **Performing Analytics with Databricks SQL**: Conduct powerful SQL-based analytics to uncover actionable insights from structured data, including sales trends and customer behavior.
* **Exploring AI and Machine Learning Capabilities**: Use the dataset to develop and train machine learning models, applying AI to forecast trends, optimize operations, and predict customer preferences.
'
TBLPROPERTIES('delta.feature.allowColumnDefaults' = 'enabled')



CREATE TABLE sales_transactions (
	`transactionID` BIGINT, 
	`customerID` BIGINT, 
	`franchiseID` BIGINT, 
	`dateTime` TIMESTAMP, 
	product STRING, 
	quantity BIGINT, 
	`unitPrice` BIGINT, 
	`totalPrice` BIGINT, 
	`paymentMethod` STRING, 
	`cardNumber` BIGINT
) USING DELTA
COMMENT '
The **Bakehouse Dataset** simulates a bakery franchise business and contains several key datasets for various analytical and AI-driven use cases. Please note that this sample dataset has been synthetically curated and is suitable for any Databricks workload.

Sample use cases for this dataset include:

* **Building Data Pipelines with Delta Live Tables**: Create automated, real-time data pipelines for efficient data ingestion, transformation, and management.
* **Performing Analytics with Databricks SQL**: Conduct powerful SQL-based analytics to uncover actionable insights from structured data, including sales trends and customer behavior.
* **Exploring AI and Machine Learning Capabilities**: Use the dataset to develop and train machine learning models, applying AI to forecast trends, optimize operations, and predict customer preferences.
'
TBLPROPERTIES('delta.feature.allowColumnDefaults' = 'enabled')
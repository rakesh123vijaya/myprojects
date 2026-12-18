select * from retail_sales;
---------------------
-- total sales and profit
---------------------
select sum(sales) AS total_sales, sum(profit) AS total_profit
from retail_sales;


--------------------
-- category sales
--------------------
select Category, sum(sales) AS category_sales
from retail_sales
group by Category
order by category_sales DESC;

--------------------
-- orders exist
--------------------
select order_id, count(distinct(order_id)) AS orders_count
from retail_sales
group by order_id;

---------------------
-- region profit
---------------------
select country, sum(profit) AS total_profit
from retail_sales
group by country
Having sum(profit) > 0
Order by total_profit DESC;

------------------
-- unit sold
------------------
select sum(quantity) as Unit_sold
from retail_sales;

----------------------
-- profit margin
----------------------
select (sum(profit) * 100.0) / nullif(sum(sales), 0) AS profit_margin
from retail_sales;

-----------------
-- AOV
----------------
select sum(sales) / nullif(count(distinct order_id), 0) AS average_order_value
from retail_sales;

-----------------
-- highest threshold
-----------------
select product_name, sales 
from retail_sales
where sales > 15000;

-----------------
-- sales exceed
----------------
select category, sum(sales) 
from retail_sales
group by category 
having sum(sales) > 15000;

----------------
-- month by month
----------------
select year(order_date) as year, month(order_date) as Month, sum(sales) as Total_sales,
sum(sales) - LAG(sum(sales)) over ( order by year(order_date), month(order_date)) as sale_cahnge
from retail_sales
group by year(order_date), month(order_date)
ORDER BY year, Month;

----------------
-- rank of each product
----------------
select product_name, rank() over(order by sum(sales) DESC )
from retail_sales
group by product_name;
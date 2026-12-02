#business queries;
# 1.What is the total electricity demand across all available states?
use electricity_grid;
select round(sum(f.demand_mw), 2) as total_demand_mw from factelectricitydemand f
join dimstate s on f.state_key = s.state_key where s.geography_type != 'Aggregate' and s.state_name != 'Unknown';
# 2. What is the average electricity demand across the available records?
select round(avg(demand_mw), 2) as avg_demand_mw from factelectricitydemand;
# 3. What are the highest and lowest electricity demand values recorded?
select max(demand_mw) as highest_demand_mw, min(demand_mw) as lowest_demand_mw from factelectricitydemand where demand_mw is not null;
# 4. How does actual electricity demand compare with peak demand?
select round(avg(demand_mw), 2) as avg_actual_demand_mw, round(avg(peak_mw), 2) as avg_peak_demand_mw from factelectricitydemand where demand_mw is not null and peak_mw is not null;
# 5. Which states have the highest electricity demand?
select s.state_name, round(sum(f.demand_mw), 2) as total_demand_mw from factelectricitydemand f
join dimstate s on f.state_key = s.state_key where s.geography_type != 'Aggregate' and s.state_name != 'Unknown'
group by s.state_name
order by total_demand_mw desc
limit 10;
# 6. Which states have the lowest electricity demand?
select s.state_name, round(sum(f.demand_mw), 2) as lowest_demand_mw from factelectricitydemand f
join dimstate s on f.state_key = s.state_key where s.geography_type != 'Aggregate' and s.state_name != 'Unknown'
group by s.state_name
order by lowest_demand_mw asc
limit 10;
# 7. How does electricity demand vary across different states?
select s.state_name, round(avg(f.demand_mw), 2) as avg_demand_mw from factelectricitydemand f
join dimstate s on f.state_key = s.state_key where s.geography_type != 'Aggregate' and s.state_name != 'Unknown'
group by s.state_name
order by avg_demand_mw desc;
# 8. Which states have recorded the highest peak electricity demand?
select s.state_name, round(max(f.peak_mw), 2) as highest_peak_demand_mw from factelectricitydemand f
join dimstate s on f.state_key = s.state_key where s.geography_type != 'Aggregate' and s.state_name != 'Unknown'
group by s.state_name order by highest_peak_demand_mw desc limit 10;
# 9. Which states show the greatest difference between average demand and peak demand?
select s.state_name, round(avg(f.peak_mw) - avg(f.demand_mw), 2) as demand_difference_mw from factelectricitydemand f
join dimstate s on f.state_key = s.state_key where s.geography_type != 'Aggregate' and s.state_name != 'Unknown'
group by s.state_name order by demand_difference_mw desc limit 10;

# 10. How does electricity demand change across different dates?
select f.full_date, round(avg(f.demand_mw), 2) as avg_demand_mw from factelectricitydemand f
join dimstate s on f.state_key = s.state_key where s.geography_type != 'Aggregate' and s.state_name != 'Unknown'
group by f.full_date order by f.full_date;
# 11. On which dates was the highest electricity demand recorded?
select f.full_date, round(max(f.demand_mw), 2) as highest_demand_mw from factelectricitydemand f
join dimstate s on f.state_key = s.state_key where s.geography_type != 'Aggregate' and s.state_name != 'Unknown'
group by f.full_date order by highest_demand_mw desc limit 10;
# 12. How does average electricity demand vary from day to day?
select f.full_date, round(avg(f.demand_mw), 2) as avg_demand_mw from factelectricitydemand f
join dimstate s on f.state_key = s.state_key where s.geography_type != 'Aggregate' and s.state_name != 'Unknown'
group by f.full_date order by f.full_date;
# 13. How does peak electricity demand change over the available period?
select f.full_date, round(avg(f.peak_mw), 2) as avg_peak_demand_mw from factelectricitydemand f
join dimstate s on f.state_key = s.state_key where s.geography_type != 'Aggregate' and s.state_name != 'Unknown'
group by f.full_date order by f.full_date;
# 14. What is the average grid frequency across all available observations?
select round(avg(f.frequency_hz), 2) as avg_grid_frequency_hz from factelectricitydemand f
join dimstate s on f.state_key = s.state_key where s.geography_type != 'Aggregate' and s.state_name != 'Unknown';   
# 15. What are the highest and lowest grid frequency readings recorded?
select max(f.frequency_hz) as highest_grid_frequency_hz, min(f.frequency_hz) as lowest_grid_frequency_hz from factelectricitydemand f
join dimstate s on f.state_key = s.state_key where s.geography_type != 'Aggregate' and s.state_name != 'Unknown';
# 16. How does grid frequency vary across different states?
select s.state_name, round(avg(f.frequency_hz), 2) as avg_grid_frequency_hz from factelectricitydemand f
join dimstate s on f.state_key = s.state_key where s.geography_type != 'Aggregate' and s.state_name != 'Unknown'
group by s.state_name order by avg_grid_frequency_hz desc;
# 17. Which states show the greatest variation in grid frequency?
select s.state_name, round(max(f.frequency_hz) - min(f.frequency_hz), 2) as grid_frequency_variation from factelectricitydemand f
join dimstate s on f.state_key = s.state_key where s.geography_type != 'Aggregate' and s.state_name != 'Unknown'
group by s.state_name order by grid_frequency_variation desc limit 10;
# 18. How many electricity records are available from each data source?
select s.source_name, count(f.demand_mw) as record_count from factelectricitydemand f
join dimsource s on f.source_key = s.source_key
group by s.source_name;
# 19. How does data availability vary across different states and sources?  
select s.state_name, src.source_name, count(f.demand_mw) as record_count from factelectricitydemand f
join dimstate s on f.state_key = s.state_key
join dimsource src on f.source_key = src.source_key
group by s.state_name, src.source_name;
# 20. Are there any missing, inconsistent or unusual values in electricity demand, peak demand and grid frequency?
select s.state_name, count(f.demand_mw) as missing_demand_count, count(f.peak_mw) as missing_peak_demand_count, count(f.frequency_hz) as missing_grid_frequency_count from factelectricitydemand f
join dimstate s on f.state_key = s.state_key where s.geography_type != 'Aggregate' and s.state_name != 'Unknown'
group by s.state_name;

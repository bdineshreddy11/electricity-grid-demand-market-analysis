#SQL Analysis:
use electricity_grid ; 
show tables;
describe grid_demand;
select * from electricity_normalized limit 10;
#Basic queries:
# 1. Retrieve all columns from the cleaned electricity table.
select * from grid_demand limit 10;
#2. Retrieve only state, demand_mw and peak_mw.
select state,demand_mw,peak_mw from grid_demand;
# 3. Find all records belonging to Telangana.
select * from grid_demand where state ="Telangana" ;
# 4. Find observations where demand is greater than 5,000 MW.
select state , demand_mw from grid_demand where  demand_mw >= 5000 ; 
# 5. Display all unique state names.
select distinct(state) from grid_demand ;
# 6. Count the number of unique states.
select  count(distinct(state)) as total_state from grid_demand;

#Filtering and sorting
#1. Find records where frequency is below 50 Hz.
select * from grid_demand where frequency_hz < 50 ;
#2. Find Telangana records where demand is above 5,000 MW.
select state ,demand_mw from grid_demand where demand_mw >5000 limit 10 ;
#3. Find records belonging to Telangana or Maharashtra.
select * from grid_demand where state ="Telangana" or state = " Maharashtra";
#4 .Display the five highest-demand observations.
select state ,  demand_mw as Highest_demand from  grid_demand  order by demand_mw desc limit 5  ;
#5 Display the five lowest-demand observations.
select * from grid_demand order by demand_mw asc limit 5
#6 Retrieve records where the state is not Telangana.
select * from grid_demand where state != "Telangana" limit 10 ;

#How does actual electricity demand compare with peak demand?
select 
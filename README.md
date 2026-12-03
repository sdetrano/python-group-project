# python-group-project

### Defined Problem - Allocating Resources to different sector relying on the historical data to prepare for a simulated july 4th. 

#### automate police dispatch protocals
#### type of "violent" crime -> whats needed for said crime aka how many officers to send
#### Figure out times units will be unavailable, and estimates for officers per day depending on historical data
#### if idk robbery -> send the force or smth
#### Observe the historical Data for a day and set up a premeditated force of officers to send, how to do that is that we need to get the average number of crime ina day per district. This should fit in well espieccally because we can chose the day. Once we have the amount of crimes we define  how many cops per district depending on the amount of crime within those days per district all based on our historical data. For example if on our selected day July 4th there is a higher average in crime on the northern district than the southern, we allocate more officers there for the day. To figure out that threshold lets assume were working with 100 cops per district. This also makes the project flexible because we can chose the date and pull the historical data straight from the database to back it instanly. We need to hardcode the average equation per district and the amount of officers. 

__ 
# general crimes:
#### disorderly conduct
#### narcotics
#### family / domestic
#### assault
#### property crimes


file_name = "baltimore_crime_2025.csv"
with open(file_name) as file_pointer:
    file_contents = file_pointer.read()

print(file_contents)



### 1 Star - Larceny
### 2 Star - Robbery
### 3 Star - Common Assault
### 4 Star - Agg. Assault
### 5 Star - Homicide

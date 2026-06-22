#most turbines are failing because of missed warning signs 
# due to the massive data logs from the IoT

#task: calculate metrics and output clear list of
#turbine IDs that are failing the anomaly rules using pandas
#anomaly meaning data points that deviate from what is normal
#or safe

# turbines require maintenance if avg temp exceeds 85
# vibration levels spike above 15 mm/s

import pandas as pd


df = pd.read_csv("telemetry_data.csv")
#print(df.head())




#calcualting metrics and aggregating data to find the turbine ids that are failing
metrics = df.groupby("turbine_id").agg({"rpm":'mean',
                                        "vibration_mm_s":'mean',
                                        "temperature_c":'mean'})
print(metrics.head())

#parse through using pandas methods
#each row is a dictionary and iterrows() pasrses through the turbine id index with its row 
failing_turb = []
for index, row in metrics.iterrows():
    if row["temperature_c"] > 85 or row["vibration_mm_s"] > 15:
        failing_turb.append(index)

print(failing_turb)











#tele_file = open("telemetry_data.csv", mode = 'r')

#line = tele_file.readline().strip()

#while line != "":
    #lst_line = line.strip().split(",")
    #print(lst_line)
    #line = tele_file.readline()



#most turbines are failing because of missed warning signs 
# due to the massive data logs from the IoT

#task: calculate metrics and output clear list of
#turbine IDs that are failing the anomaly rules using pandas
#anomaly meaning data points that deviate from what is normal
#or safe

# turbines require maintenance if avg temp exceeds 85
# vibration levels spike above 15 mm/s

import pandas as pd

tele_file = open("telemetry_data(in).csv", mode = 'r')

content = tele_file.read()
print(content)

tele_file.close()

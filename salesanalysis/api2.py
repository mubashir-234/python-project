import requests as r
import calculator as c
from datetime import datetime,timedelta


today=datetime.now()
week_ago=today-timedelta(days=7)

start_date = week_ago.strftime("%Y-%m-%d")
end_date = today.strftime("%Y-%m-%d")

try:
    data=c.getweeklyupdate(start_date,end_date)
    tabularform=c.dataframe(data)
    print(tabularform)
    c.savefile(tabularform)
    
except r.exceptions.Timeout:
   print("Error: The server took too long to respond.")

except r.exceptions.ConnectionError:
   print("Error: Unable to connect. Check your internet connection.")

except r.exceptions.HTTPError as e:
    print("HTTP Error:", e)

except r.exceptions.JSONDecodeError:
    print("Error: Unable to decode the JSON response.")


except KeyError as e:
    print("Error: Requested data was not found:", e)

except Exception as e:
    print("Unexpected error:", e)


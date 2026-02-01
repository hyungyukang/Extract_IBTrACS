import netCDF4 as nc
import numpy as np
import datetime
#import matplotlib
##matplotlib.use("Agg")
#import matplotlib.pyplot as plt
#from mpl_toolkits.axes_grid1 import make_axes_locatable
#import matplotlib.pyplot as plt
#import xarray as xr

#---------------------------

#hurName = "IDA"
#hyear = "2021"
#stime = "2021-08-27_00:00:00"

hurName = "MELISSA"
hyear = "2025"
stime = "2025-10-21_00:00:00"

inFile = "./IBTrACS.ALL.v04r01.nc"

fcstTime = 120
dh = 6


refTime = "1858-11-17_00:00:00"

inDS = nc.Dataset(inFile)

nstorm = inDS.dimensions['storm'].size
nchar = inDS.dimensions['char128'].size
ntime = inDS.dimensions['date_time'].size

#---------------------------

print("Hurricane name =", hurName)
print("Date = ", stime)

#---------------------------

# Date setup ---------------

temp1 = stime.split("_")
temp1date = temp1[0]
temp1time = temp1[1]

temp2date = temp1date.split("-")
temp2time = temp1time.split(":")

syy = int(temp2date[0])
smm = int(temp2date[1])
sdd = int(temp2date[2])
shh = int(temp2time[0])

csyy = temp2date[0]
csmm = temp2date[1]
csdd = temp2date[2]
cshh = temp2time[0]

startdate = datetime.date(syy,smm,sdd)
starthour = datetime.time(shh,0,0)
starttime = datetime.datetime.combine(startdate,starthour)
endtime = starttime + datetime.timedelta(hours=fcstTime)

ceyy = endtime.strftime('%Y')
cemm = endtime.strftime('%m')
cedd = endtime.strftime('%d')
cehh = endtime.strftime('%H')


# Reference date
temp1 = refTime.split("_")
temp1date = temp1[0]
temp1time = temp1[1]

temp2date = temp1date.split("-")
temp2time = temp1time.split(":")

ryy = int(temp2date[0])
rmm = int(temp2date[1])
rdd = int(temp2date[2])
rhh = int(temp2time[0])

refdate = datetime.date(ryy,rmm,rdd)
refhour = datetime.time(rhh,0,0)
reftime = datetime.datetime.combine(refdate,refhour)

# Compute diff days
difftime = starttime - reftime

#---------------------------

# Get time info from ibtracs
timeinfo = inDS.variables['time'][:,:]

# Get lat/lon info
lon = inDS.variables['lon'][:,:]
lat = inDS.variables['lat'][:,:]

# Get min sealevel pressure
mslp = inDS.variables['usa_pres']

#---------------------------

# Output file name
cstime = csyy+csmm+csdd+cshh
cetime = ceyy+cemm+cedd+cehh

#foutName = hurName+"_"+cstime+"-"+cetime+".txt"
foutName = hurName+"_"+hyear+".txt"

fout = open(foutName,"w")

#---------------------------

# Search hurricane ---------
hurricaneNames = inDS.variables['name'][:,:]

nname = len(hurName)

stormID  = 0

for i in range(nstorm):

    # Compare the first character
    firstChar  = hurricaneNames[i][0].decode("utf-8")
    secondChar = hurricaneNames[i][1].decode("utf-8")

    try:
       thirdChar  = hurricaneNames[i][2].decode("utf-8")
    except:
       thirdChar  = "#"

    hurNameObs3Char = firstChar + secondChar + thirdChar
    hurNameTest3Char = hurName[0:3]

    if ( hurNameTest3Char == hurNameObs3Char ):
       hurNameOBS = ""
       for j in range(nname):
           try:
              char1 = hurricaneNames[i][j].decode("utf-8")
           except:
              char1 = "#"

           hurNameOBS += char1

       if ( hurNameOBS == hurName):
          stormID = i
          firstday = timeinfo[stormID,0]
          firsttime = reftime + datetime.timedelta(days=firstday)

          cyy = int(firsttime.strftime('%Y'))
          cmm = int(firsttime.strftime('%m'))
          cdd = int(firsttime.strftime('%d'))
          chh = int(firsttime.strftime('%H'))

          if ( syy == cyy ):
             fcsth = 0
             for k in range(ntime):
                 try:
                    hday = timeinfo[stormID,k]
                    htime = reftime + datetime.timedelta(days=hday)
                 except:
                    hday = 0
                    htime = reftime

                 hour = int(htime.strftime('%H'))

                 if ( htime >= firsttime and  hour%dh == 0):

                    yy = htime.strftime('%Y')
                    mm = htime.strftime('%m')
                    dd = htime.strftime('%d')
                    hh = htime.strftime('%H')

                    dateStr = yy+"-"+mm+"-"+dd+"_"+hh+":00"

                    print(dateStr,mslp[stormID,k],lon[stormID,k],lat[stormID,k])
                    fout.write(dateStr+" "+str(mslp[stormID,k])+" "+str(lon[stormID,k])+" "+str(lat[stormID,k])+'\n')

                    #print(fcsth,mslp[stormID,k],lon[stormID,k],lat[stormID,k])
                    #fout.write(str(fcsth)+" "+str(mslp[stormID,k])+" "+str(lon[stormID,k])+" "+str(lat[stormID,k])+'\n')

                    fcsth += dh

#---------------------------
#---------------------------
#---------------------------
#---------------------------
#---------------------------
#---------------------------
#---------------------------
#---------------------------
#---------------------------

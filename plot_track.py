#################################################################
#
# Cross-section plot using E3SM zppy regridded output
#
#
#
#
#
#
#
#
#################################################################

import os
import netCDF4 as nc
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from mpl_toolkits.axes_grid1 import make_axes_locatable
import matplotlib.ticker as ticker
import xarray as xr
import datetime
from dateutil.relativedelta import relativedelta
from copy import copy
from matplotlib.colors import LinearSegmentedColormap
from mpl_toolkits.basemap import Basemap

import cartopy.feature as cfeature
import cartopy.crs as ccrs
import cartopy.mpl.ticker as cticker
from cartopy.util import add_cyclic_point


# Read data ===================================================

#fileo = 'Ida_2021082700.obs'
fileo = 'MELISSA_2025.txt'

lono = []
lato = []
prso = []

of = open(fileo,'r')
for line in of.readlines():
    temp1 = line.strip('\n')
    temp2 = temp1.split(' ')
    #temp2 = temp1.split('\t')
    prso.append(float(temp2[1]))
    lono.append(float(temp2[2]))
    lato.append(float(temp2[3]))
of.close

#----------------------------------

ftime = np.zeros(len(lono))
dh = 6.0

for i in range(len(lono)):
    ftime[i] = dh*i


#----------------------------------


# Track Display =====================================================

#mlatll = 15.0
#mlatur = 42.0
#mlonll = -100.0
#mlonur = -70.0

mlatll = 10.0
mlatur = 37.0
mlonll = -85.0
mlonur = -55.0

cent_lon = 0.5*(mlonll + mlonur)
cent_lat = 0.5*(mlatll + mlatur)

true_lat1 = cent_lat-5.0
true_lat2 = cent_lat+5.0

m = Basemap(projection='lcc',lon_0=cent_lon,lat_0=cent_lat,lat_1=true_lat1,lat_2=true_lat2,\
            llcrnrlat=mlatll,urcrnrlat=mlatur,\
            llcrnrlon=mlonll,urcrnrlon=mlonur,\
            rsphere=6371200.,resolution='l',area_thresh=1000.)

lon_line_interval = 5.0 # Parallels line interval (deg)
lat_line_interval = 5.0 # Meridians line interval (deg)
m.drawstates(color='grey',linewidth=0.5)
m.drawcoastlines(color='grey',linewidth=0.5)
m.drawparallels(np.arange(-90.0, 90.0 ,lon_line_interval),labels=[1,0,0,0],linewidth=0.5,color='grey')
m.drawmeridians(np.arange(-180.0, 180.0,lat_line_interval),labels=[0,0,0,1],linewidth=0.5,color='grey')
#m.drawlsmask(land_color='wheat',ocean_color='#acddfe')
m.drawlsmask(land_color='#f4e9c1',ocean_color='#d1dcef')

#---------

x, y = m(lono,lato)
m.plot(x,y,'o-',markersize=3,mfc='k',color='k', lw=1, zorder=5,label="Observation")

#plt.text(x[0]*1.00, y[0]*0.90, "2021-08-27 00 UTC", fontsize=8, ha='center',va='top')
#plt.text(x[-1]*1.00, y[-1]*1.01, "2021-09-02 00 UTC", fontsize=8, ha='center',va='bottom')

x, y = m(lono[1::2],lato[1::2])
m.plot(x,y,'o',markersize=3,mfc='w',color='k', lw=1, zorder=5)

#---------

plt.legend(loc='lower left')
plt.savefig("fig.png",bbox_inches='tight',dpi=200)
plt.close()

# Intensity Display =====================================================

fig,ax = plt.subplots(1,1,figsize=(6.0,3.5))
ax.plot(ftime,prso,marker='o',color='k',label="Observation",lw=1.5,markersize=4)

space = 24
ax.xaxis.set_major_locator(ticker.MultipleLocator(space))

plt.grid(which='major',ls='--',lw=0.5)

plt.xlabel("Forecast hour")
plt.ylabel("Mean SLP (hPa)")
plt.legend()
plt.savefig("fig_intensity.png",bbox_inches='tight',dpi=200)
plt.close()

from scipy import constants
print(constants.pi)

#constant units: all list of units under the constant can be seen with dir() function.
from scipy import constants
print(dir(constants))

#unit categories: metric, binary, mass, angle, time, length, pressure, volume, speed, temp, energy, power, force

#metric (si):
from scipy import constants
print(constants.yotta) 
print(constants.zetta) 
print(constants.exa) 
print(constants.peta) 
print(constants.tera) 
print(constants.giga) 
print(constants.mega) 
print(constants.hecto) 
print(constants.deka) 
print(constants.deci) 
print(constants.centi) 
print(constants.milli) 
print(constants.micro) 
print(constants.nano) 
print(constants.pico) 
print(constants.femto) 
print(constants.atto) 
print(constants.zepto) 


#binary prefixes:
print(constants.kibi)
print(constants.kibi)
print(constants.mebi)
print(constants.gibi)
print(constants.tebi)
print(constants.pebi)
print(constants.exbi)
print(constants.zebi)
print(constants.yobi)

#mass: 
from scipy import constants
print(constants.gram)
print(constants.metric_ton)
print(constants.grain)
print(constants.lb)
print(constants.pound)
print(constants.ounce)
print(constants.stone)
print(constants.long_ton)
print(constants.short_ton)
print(constants.troy_ounce)
print(constants.troy_pound)
print(constants.carat)
print(constants.atomic_mass)
print(constants.m_u)
print(constants.u)

# angle:
from scipy import constants
print(constants.degree)
print(constants.arcmin)
print(constants.arcminute)
print(constants.arcsec)
print(constants.arcsecond)


#Time:
from scipy import constants

print(constants.minute)   # 60 seconds
print(constants.hour)     # 3600 seconds
print(constants.day)      # 86400 seconds
print(constants.week)     # 7 days
print(constants.year)     # 365 days
print(constants.Julian_year)  # 365.25 days

#length
from scipy import constants
print(constants.inch)
print(constants.foot)
print(constants.yard)
print(constants.mile)
print(constants.mil)
print(constants.pt)   # point
print(constants.angstrom)
print(constants.nautical_mile)
print(constants.fermi)

#temparature
from scipy import constants
print(constants.zero_Celsius)  # 273.15 K
print(constants.degree_Fahrenheit)

#energy
from scipy import constants
print(constants.eV)  # electron volt
print(constants.calorie)
print(constants.calorie_th)
print(constants.calorie_IT)
print(constants.erg)
print(constants.Btu)

#power
from scipy import constants
print(constants.hp)  # horsepower

#Pressure Constants
from scipy import constants
print(constants.atm)
print(constants.bar)
print(constants.torr)
print(constants.mmHg)
print(constants.psi)

#Volume Constants
from scipy import constants
print(constants.liter)
print(constants.gallon)
print(constants.barrel)

#Speed Constants
from scipy import constants
print(constants.speed_of_light)
print(constants.mach)
print(constants.knot)

#force
from scipy import constants
print(constants.dyn)   # dyne
print(constants.lbf)   # pound-force
print(constants.kgf)   # kilogram-force
# METEO_MAPROJECT

METEO_MAPROJECT is a Python-based project for analyzing meteorological data, focusing on satellite and ground measurements. This project involves processing data from EUMETSAT and various ground measurement stations.

## Usage

### Satelite Data Access

The EUMETSAT satelite data can be accessed and processed using the scripts provided in the `EUMETSAT` directory.


### Groundmeasurement Data

Groundmeasurement data from Citysens and Hittistetten can be found in the directory `Weatherstations`.


### Satellite Data Reading and Processing

Satellite data reading and processing are handled by notebooks in the `Sat_Read_n_Process` directory.
The main script for calculating the global horizontal irradiance (GHI) value is `Heliosat2.ipynb`.


## Directory Structure
```
METEO_MAPROJECT/
├── EUMETSAT/
│   ├── eumdac_available_channels.txt
│   ├── MSG_access.py
│   └── MSG_NowAccess.py
├── Sat_Read_n_Process/
│   ├── month_satdata/
│   │   ├── sommer_june23_HRV.csv
│   │   └── winter_dec23_HRV.csv
│   ├── Read_Satdata/
│   │   ├── Month_Reader_HRV_autoRun.ipynb
│   │   └── Month_Reader_HRV.ipynb
│   ├── validation/
│   │   ├── validation_summer/
│   │   │   ├── Hittistetten_juni_final.csv
│   │   │   ├── Mehringen_dwd_GS.csv
│   │   │   ├── RMSE_BIAS_Berechnung_Sommer.ipynb
│   │   │   └── summer_GHI_Rozenberg.csv
│   │   ├── validation_winter/
│   │   │   ├── Hittistetten_dezember_final.csv
│   │   │   ├── Mehringen_dwd_GS_winter.csv
│   │   │   ├── RMSE_BIAS_Berechnung_Winter.ipynb
│   │   │   └── winter_GHI_Rozenberg.csv
│   └── Heliosat2.ipynb
├── Weatherstations/
│   ├── citysens/
│   │   ├── docker-compose.yml
│   │   ├── telegraf_blaubeurer_str.conf
│   │   ├── telegraf_tierpark.conf
│   │   └── telegraf_weinhof.conf
│   │   └── URL_appender.ipynb
│   └── pyranometer_hittistetten/
│       └── Hittistetten_ncfile_to_SGRG.ipynb
├── .gitignore
└── README.md
```

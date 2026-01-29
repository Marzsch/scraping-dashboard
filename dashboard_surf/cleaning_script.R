renv::restore()

# Loading the packages

library(dplyr)
library(stringr)

file.exists("../surf_scrap/Output/Surf.csv")

surf = read.csv("../surf_scrap/Output/Surf.csv")


# Transformation des données

surf_clean = surf %>%
  mutate(
    # ---- VAGUES ----
    wave_min = as.numeric(str_extract(waves_size, "^[0-9.]+")),
    wave_max = as.numeric(str_extract(waves_size, "(?<=-)[0-9.]+")),
    wave_mean = (wave_min + wave_max) / 2,
    
    # ---- VENT ----
    wind_speed = as.numeric(wind_speed),
    is_north_wind = str_detect(wind_direction, "Nord")
  ) %>%
  # ---- TABLEAU FINAL ----
select(
  Date,
  hour,
  wave_mean,
  wind_speed,
  wind_direction,
  is_north_wind
)

# Sauvegarde du fichier final localement
write.csv(surf_clean, "Surf_clean.csv", row.names = FALSE)


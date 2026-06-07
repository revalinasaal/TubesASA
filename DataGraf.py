# DATASET GRAF KOTA SEMARANG
#//////////////////////////////////////////////////////////////////////////////////////////////////////

graph = {

    "Kel.Semarang Tengah":{
        "Kel.Semarang Barat": 20,
        "Kel.Semarang Timur": 15,
        "Kel.Tembalang": 10,
        "Kel.Semarang Selatan": 25,
        "Kel.Gayamsari": 30
    },

    "Kel.Semarang Barat":{
        "Kel.Ngaliyan": 40
    },

    "Kel.Ngaliyan":{
        "Kel.Semarang Utara": 60
    },

    "Kel.Semarang Timur":{
        "Kel.Semarang Utara": 150
    },

    "Kel.Tembalang":{
        "Kel.Banyumanik": 10
    },

    "Kel.Banyumanik":{
        "Kel.Gunungpati": 10
    },

    "Kel.Gunungpati":{
        "Kel.Mijen": 15
    },

    "Kel.Mijen":{
        "Kel.Tugu": 20
    },

    "Kel.Tugu":{},

    "Kel.Semarang Selatan":{
        "Kel.Candisari": 20
    },

    "Kel.Candisari":{
        "Kel.Gajahmungkur": 25
    },

    "Kel.Gajahmungkur":{
        "Kel.Semarang Utara": 80
    },

    "Kel.Gayamsari":{
        "Kel.Pedurungan": 25
    },

    "Kel.Pedurungan":{
        "Kel.Genuk": 20
    },

    "Kel.Genuk":{
        "Kel.Semarang Utara": 90
    },

    "Kel.Semarang Utara":{}
}

#///////////////////////////////////////////////////////////////////////////////////////////////////
# Nilai heuristik h(n)
# Ditentukan berdasarkan asumsi kedekatan relatif terhadap lokasi tujuan

heuristics ={

    "Kel.Semarang Tengah": 100,
    "Kel.Mijen": 110,
    "Kel.Gunungpati": 100,
    "Kel.Banyumanik": 90,
    "Kel.Semarang Utara": 0,
    "Kel.Gajahmungkur": 40,
    "Kel.Semarang Selatan": 20,
    "Kel.Candisari": 55,
    "Kel.Tembalang": 95,
    "Kel.Pedurungan": 40,
    "Kel.Genuk": 25,
    "Kel.Gayamsari": 35,
    "Kel.Semarang Timur": 20,
    "Kel.Semarang Barat": 45,
    "Kel.Tugu": 65,
    "Kel.Ngaliyan": 75
}
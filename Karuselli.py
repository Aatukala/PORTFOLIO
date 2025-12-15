pituus = input("Kuinka pitkä sinä olet? ")
vanhuus = input("Kuinka vanha sinä olet? ")

pituus_cm = float(pituus)
vanhuus_v = float(vanhuus)

if pituus_cm < 160:
    print("Olet liian lyhyt päästäksesi karuselliin.")
else:
    if vanhuus_v > 7:
        print("Olet tarpeeksi pitkä ja vanha karusellia varten!")
    else:
        print("Olet tarpeeksi pitkä muttet tarpeeksi vanha karuselliin.")
        print("Et pääse karuselliin! >:(")
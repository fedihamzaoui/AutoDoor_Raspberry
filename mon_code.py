import RPi.GPIO as GPIO
import time

# === Configuration ===
GPIO.setmode(GPIO.BOARD)   # Utilisation de la numerotation physique

# === Definition des broches ===
PIR_PIN = 11     # Pin physique 11 (GPIO17)
IN1 = 16         # Pin physique 16 (GPIO23)
IN2 = 18         # Pin physique 18 (GPIO24)
EN = 22          # Pin physique 22 (GPIO25)
led = 7          # Pin physique 7 (GPIO4)

# === Configuration des broches ===
GPIO.setup(PIR_PIN, GPIO.IN)      # Entree du capteur PIR
GPIO.setup(IN1, GPIO.OUT)         # Commande moteur
GPIO.setup(IN2, GPIO.OUT)
GPIO.setup(EN, GPIO.OUT)
GPIO.setup(led, GPIO.OUT)

# === Initialisation du moteur (arrete) ===
GPIO.output(IN1, GPIO.LOW)
GPIO.output(IN2, GPIO.LOW)
GPIO.output(EN, GPIO.LOW)
GPIO.output(led, GPIO.LOW)

print("Simulation PIR + moteur demarree...")
time.sleep(2)

# === Boucle principale ===
try:
    while True:
        if GPIO.input(PIR_PIN):  # Mouvement detecte
            print("Mouvement detecte : OUVERTURE PORTE")
            GPIO.output(EN, GPIO.HIGH)
            GPIO.output(IN1, GPIO.HIGH)
            GPIO.output(IN2, GPIO.LOW)
            GPIO.output(led, GPIO.HIGH)
        else:  # Aucun mouvement
            print("Aucun mouvement : FERMETURE PORTE")
            GPIO.output(EN, GPIO.LOW)
            GPIO.output(IN1, GPIO.LOW)
            GPIO.output(IN2, GPIO.LOW)
            GPIO.output(led, GPIO.LOW)
        time.sleep(1)

# === Interruption (CTRL+C) ===
except KeyboardInterrupt:
    print("Arret du programme.")
    GPIO.cleanup()

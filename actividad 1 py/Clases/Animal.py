class Animal:
    def __init__(self, Nombre, Peso, Propietario, fecha_cumpleaños, fecha_ultima_vacuna):
        self.Anombre = Nombre
        self.Apeso = Peso
        self.Adueño = Propietario
        self.Acumple = fecha_cumpleaños
        self.Avacuna = fecha_ultima_vacuna

    def get_nombre(self):
        return self.Anombre

    def get_peso(self):
        return self.Apeso

    def get_dueño(self):
        return self.Adueño

    def get_cuempleaños(self):
        return self.Acumple

    def get_vacuna(self):
        return self.Avacuna

    def set_nombre(self, nombre):
        self.Anombre = nombre

    def set_peso(self, peso):
        self.Apeso = peso

    def set_propietario(self, propietario):
        self.Adueño = propietario

    def set_fecha_cumpleaños(self, fecha_cumpleaños):
        self.Acumple = fecha_cumpleaños

    def set_fecha_ultima_vacuna(self, fecha_ultima_vacuna):
        self.Avacuna = fecha_ultima_vacuna

    def enviar_datos(self):
        print(f"el nombre del animal es: {self.Anombre} su peso: {self.Apeso} el dueños es: {self.Adueño} su fecha de cumpleaños es: {self.Acumple} y la ultima vacunacion fue el: {self.Avacuna}")
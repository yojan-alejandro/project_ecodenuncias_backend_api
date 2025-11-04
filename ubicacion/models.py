from django.db import models

NOMBRE_TERRITORIAL = [
    ('territorial centro', 'Territorial Centro'),
    ('territorial norte', 'Territorial Norte'),
    ('territorial páramo de oriente', 'Territorial Páramo de Oriente'),
    ('territorial macizo colombiano', 'Territorial Macizo Colombiano'),
    ('territorial pátia', 'Territorial Pátia'),
    ('territorial pacífico', 'Territorial Pacífico'),
    ('territorial piamonte', 'Territorial Piamonte'),
]

NOMBRE_DEPENDENCIA = [
    ('recursos naturales renovables', 'Recursos Naturales Renovables'),
    ('control y vigilancia ambiental', 'Control y Vigilancia Ambiental'),
    ('educación y participación ciudadana', 'Educación y Participación Ciudadana'),
]

NOMBRE_MUNICIPIO = [
    ('El_Tambo', 'El Tambo'),
    ('Morales', 'Morales'),
    ('Cajibío', 'Cajibío'),
    ('Piendamó', 'Piendamó'),
    ('Popayán', 'Popayán'),
    ('Timbío', 'Timbío'),
    ('Puracé', 'Puracé'),
    ('Sotará', 'Sotará'),
    ('Puerto_Tejada', 'Puerto Tejada'),
    ('Miranda', 'Miranda'),
    ('Padilla', 'Padilla'),
    ('Villarica', 'Villarica'),
    ('Guachené', 'Guachené'),
    ('Corinto', 'Corinto'),
    ('Buenos_Aires', 'Buenos Aires'),
    ('Caloto', 'Caloto'),
    ('Santander_de_Quilichao', 'Santander de Quilichao'),
    ('Suárez', 'Suárez'),
    ('Caldono', 'Caldono'),
    ('Jambaló', 'Jambaló'),
    ('Páez', 'Páez'),
    ('Inzá', 'Inzá'),
    ('Totoró', 'Totoró'),
    ('Silvia', 'Silvia'),
    ('Toribío', 'Toribío'),
    ('Rosas', 'Rosas'),
    ('La_Sierra', 'La Sierra'),
    ('La_Vega', 'La Vega'),
    ('Almaguer', 'Almaguer'),
    ('San_Sebastián', 'San Sebastián'),
    ('Santa_Rosa', 'Santa Rosa'),
    ('Argelia', 'Argelia'),
    ('Balboa', 'Balboa'),
    ('Sucre', 'Sucre'),
    ('Patía', 'Patía'),
    ('Bolívar', 'Bolívar'),
    ('Mercaderes', 'Mercaderes'),
    ('Florencia', 'Florencia'),
    ('López_de_Micay', 'López de Micay'),
    ('Timbiquí', 'Timbiquí'),
    ('Guapi', 'Guapi'),
    ('Piamonte', 'Piamonte'),
]

class Territorial(models.Model):
    nombre_territorial = models.CharField(max_length=50, choices=NOMBRE_TERRITORIAL, unique=True)
    descripcion_territorial = models.CharField(max_length=200, blank=True)

    def __str__(self):
        return self.get_nombre_territorial_display()

    class Meta:
        verbose_name = "Territorial"
        verbose_name_plural = "Territoriales"

class Municipio(models.Model):
    nombre_municipio = models.CharField(max_length=100, choices=NOMBRE_MUNICIPIO)
    territorial = models.ForeignKey(Territorial, on_delete=models.PROTECT)

    class Meta:
        unique_together = ('nombre_municipio', 'territorial')
        verbose_name = "Municipio"
        verbose_name_plural = "Municipios"

    def __str__(self):
        return f"{self.nombre_municipio} ({self.territorial})"

class Oficina(models.Model):
    nombre = models.CharField(max_length=100)
    direccion = models.CharField(max_length=200)
    municipio = models.ForeignKey(Municipio, on_delete=models.PROTECT)

    class Meta:
        unique_together = ('nombre', 'municipio')
        verbose_name = "Oficina"
        verbose_name_plural = "Oficinas"

    def __str__(self):
        return f"{self.nombre} - {self.municipio.nombre_municipio}"

class Dependencia(models.Model):
    nombre_dependencia = models.CharField(max_length=60, choices=NOMBRE_DEPENDENCIA)
    descripcion_dependencia = models.CharField(max_length=200, blank=True)
    oficina = models.ForeignKey(Oficina, on_delete=models.PROTECT)
    correo_dependencia = models.EmailField(blank=True)
    telefono_dependencia = models.CharField(max_length=10, blank=True)

    class Meta:
        unique_together = ('nombre_dependencia', 'oficina')
        verbose_name = "Dependencia"
        verbose_name_plural = "Dependencias"

    def __str__(self):
        return f"{self.get_nombre_dependencia_display()} - {self.oficina.nombre}"
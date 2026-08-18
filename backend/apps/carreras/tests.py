import pytest

from apps.caballos.models import Caballo
from apps.eventos.models import EstadoModeracion, Evento
from apps.lugares.models import Lugar, TipoLugar
from apps.personas.models import Cuidador, Propietario, Stud

from .models import Carrera, Participacion


@pytest.mark.django_db
def test_participacion_rellena_snapshots():
    lugar = Lugar.objects.create(nombre="Pista El Gaucho", tipo=TipoLugar.PISTA)
    evento = Evento.objects.create(
        nombre="Gran Jornada de Sauce", slug="gran-jornada-de-sauce", lugar=lugar
    )
    carrera = Carrera.objects.create(evento=evento, numero=1, distancia_metros=350)
    caballo = Caballo.objects.create(nombre="Don Charo", slug="don-charo")
    propietario = Propietario.objects.create(nombre="Juan Pérez", slug="juan-perez")
    stud = Stud.objects.create(nombre="El Triunfo", slug="el-triunfo")
    cuidador = Cuidador.objects.create(nombre="Carlos Gómez", slug="carlos-gomez")

    participacion = Participacion.objects.create(
        carrera=carrera,
        caballo=caballo,
        propietario=propietario,
        stud=stud,
        cuidador=cuidador,
    )

    assert participacion.nombre_caballo_snapshot == "Don Charo"
    assert participacion.propietario_snapshot == "Juan Pérez"
    assert participacion.stud_snapshot == "El Triunfo"
    assert participacion.cuidador_snapshot == "Carlos Gómez"


@pytest.mark.django_db
def test_evento_estado_y_moderacion_separados():
    evento = Evento.objects.create(
        nombre="Jornada", slug="jornada", moderacion=EstadoModeracion.PENDIENTE
    )
    assert evento.estado == "BORRADOR"
    assert evento.moderacion == EstadoModeracion.PENDIENTE

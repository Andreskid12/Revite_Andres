from src.models.clientes import Cliente
from src.models.reservas import Reserva

# ── Clientes de prueba ─────────────────────────────────────────────
clientes = [
    Cliente(1, "Juan Pérez",  "123456", "Mzb casa 8 Barrio Norte",    "3112055471", "https://randomuser.me/api/portraits/men/1.jpg"),
    Cliente(2, "María López", "654321", "Manzana H Casa 6 B. Blanco", "3200045678", "https://randomuser.me/api/portraits/women/2.jpg"),
    Cliente(3, "Carlos Ruiz", "111222", "Cra 5 # 12-34 Apto 201",     "3154449900", "https://randomuser.me/api/portraits/men/3.jpg"),
    Cliente(4, "Ana Gómez",   "333444", "Cll 8 # 3-21 Casa 5",        "3009871234", "https://randomuser.me/api/portraits/women/4.jpg"),
]

# ── Reservas ───────────────────────────────────────────────────────
reservas = []

# ── Carros disponibles ─────────────────────────────────────────────
carros = [
    {"placa": "ABC 123", "dueno": "Francisco Gil",  "foto": "https://images.unsplash.com/photo-1549317661-bd32c8ce0db2?w=300"},
    {"placa": "XYZ 890", "dueno": "Marta Ospina",   "foto": "https://images.unsplash.com/photo-1552519507-da3b142c6e3d?w=300"},
    {"placa": "DEF 456", "dueno": "Pedro Vargas",   "foto": "https://images.unsplash.com/photo-1541899481282-d53bffe3c35d?w=300"},
    {"placa": "GHI 789", "dueno": "Luz Marina Gil", "foto": "https://images.unsplash.com/photo-1503376780353-7e6692767b70?w=300"},
    {"placa": "JKL 012", "dueno": "Antonio Reyes",  "foto": "https://images.unsplash.com/photo-1494976388531-d1058494cdd8?w=300"},
]

# ── Horarios fijos ─────────────────────────────────────────────────
horarios = ["5:00 am", "5:30 am", "6:00 am"]

# ── Destinos disponibles ───────────────────────────────────────────
destinos = [
    "Sector Norte", "Sector Sur", "Sector Centro",
    "Sector Oriente", "Sector Occidente", "Sector Industrial",
    "Sector Universitario", "Sector Comercial",
    "Sector Residencial", "Sector Aeropuerto",
]

# ── Contador de tickets ────────────────────────────────────────────
_ticket_counter = [1]

def gen_ticket():
    t = f"TKT-{_ticket_counter[0]:03d}"
    _ticket_counter[0] += 1
    return t

# ── Cupos por horario (5 carros x 4 puestos = 20) ─────────────────
MAX_CUPO = 20

def cupos_disponibles(horario):
    usados = sum(1 for r in reservas if r.get_horario() == horario and r.get_estado() != "CANCELADA")
    return MAX_CUPO - usados

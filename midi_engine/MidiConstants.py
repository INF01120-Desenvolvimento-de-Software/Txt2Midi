"""Constantes MIDI: notas base, instrumentos, durações em ticks e limites."""

# CONSTANTES DE NOTAS BASE:

NOTE_A = 69
NOTE_B = 71
NOTE_C = 60
NOTE_D = 62
NOTE_E = 64
NOTE_F = 65
NOTE_G = 67

# CONSTANTES DE INSTRUMENTOS:

BANDONEON = 23
TUBULAR_BELLS = 14
BAGPIPES = 109
AGOGO = 113
PIPE_ORGAN = 19

SEASHORE = 122
TRUMPET = 56
TUBA = 58
VIOLIN = 40
CELLO = 42

KALIMBA = 108
ELECTRIC_BASS = 33
ELECTRIC_GUITAR = 26
ACOUSTIC_GUITAR = 24
ACCORDION = 21

HARMONICA = 22
MARIMBA = 12
FLUTE = 73
CLARINET = 71
PIANO = 0

CONTRABASS = 43
BANJO = 105
OCARINA = 79
SOPRANO_SAX = 64
XYLOPHONE = 13

STRINGS = 48


# CONSTANTES DE DURAÇÕES:

DURATION_WHOLE = 1920
DURATION_HALF = 960
DURATION_QUARTER = 480
DURATION_EIGHTH = 240
DURATION_SIXTEENTH = 120
DURATION_THIRTY_SECOND = 60
DURATION_SIXTY_FOURTH = 30

# CONSTANTES DE INSTRUMENTOS BASE:

HARPSICHORD = 6
BASSOON = 70

# CONSTANTES DE OITAVAS, VOZES E ESCALA:

SEMITONES_PER_OCTAVE = 12
MAX_OCTAVE_OFFSET = 36
MIN_BASE_OCTAVE = 4
MAX_BASE_OCTAVE = 8
MAX_MIDI_NOTE = 127
TOTAL_VOICES = 4
MIN_VOICE_OCTAVE = 1
MAX_VOICE_OCTAVE = 8

# CONSTANTES DE ANDAMENTO:

TEMPO_UP = ">"
TEMPO_DOWN = "<"
TEMPO_MARKERS = (TEMPO_UP, TEMPO_DOWN)

# OUTRAS CONSTANTES

MAX_INSTRUMENTS = 128
VOLUME_MULTIPLIER = 2

MIDI_EXTENSION = ".mid"
DEFAULT_OUTPUT_FILENAME = "musica_gerada" + MIDI_EXTENSION

INSTRUMENT_NAMES = (
    "Piano de Cauda",
    "Piano Brilhante",
    "Piano Elétrico",
    "Piano Honky-Tonk",
    "Piano Elétrico 1",
    "Piano Elétrico 2",
    "Cravo",
    "Clavineta",
    "Celesta",
    "Glockenspiel",
    "Caixa de Música",
    "Vibrafone",
    "Marimba",
    "Xilofone",
    "Sinos Tubulares",
    "Dulcimer",
    "Órgão Drawbar",
    "Órgão Percussivo",
    "Órgão Rock",
    "Órgão de Tubos",
    "Órgão de Palheta",
    "Acordeão",
    "Gaita",
    "Bandoneon",
    "Violão (Nylon)",
    "Violão (Aço)",
    "Guitarra Jazz",
    "Guitarra Limpa",
    "Guitarra Abafada",
    "Guitarra Overdrive",
    "Guitarra Distorcida",
    "Harmônicos Guit.",
    "Baixo Acústico",
    "Baixo Elét. (Ded.)",
    "Baixo Elét. (Pal.)",
    "Baixo Fretless",
    "Baixo Slap 1",
    "Baixo Slap 2",
    "Baixo Sint. 1",
    "Baixo Sint. 2",
    "Violino",
    "Viola",
    "Violoncelo",
    "Contrabaixo",
    "Cordas Tremolo",
    "Cordas Pizzicato",
    "Harpa Orquestral",
    "Tímpanos",
    "Conjunto Cordas 1",
    "Conjunto Cordas 2",
    "Cordas Sint. 1",
    "Cordas Sint. 2",
    "Coral Aahs",
    "Voz Oohs",
    "Voz Sintética",
    "Impacto Orquestral",
    "Trompete",
    "Trombone",
    "Tuba",
    "Trompete Surdina",
    "Trompa",
    "Seção de Metais",
    "Metais Sint. 1",
    "Metais Sint. 2",
    "Sax Soprano",
    "Sax Alto",
    "Sax Tenor",
    "Sax Barítono",
    "Oboé",
    "Corne Inglês",
    "Fagote",
    "Clarinete",
    "Flautim",
    "Flauta",
    "Flauta Doce",
    "Flauta de Pã",
    "Garrafa Soprada",
    "Shakuhachi",
    "Assobio",
    "Ocarina",
    "Lead Quadrada",
    "Lead Dente Serra",
    "Lead Calíope",
    "Lead Chiff",
    "Lead Charang",
    "Lead Voz",
    "Lead Quintas",
    "Lead Baixo + Lead",
    "Pad Nova Era",
    "Pad Quente",
    "Pad Polissint",
    "Pad Coral",
    "Pad Arco",
    "Pad Metálico",
    "Pad Halo",
    "Pad Sweep",
    "Chuva (FX)",
    "Trilha Sonora (FX)",
    "Cristal (FX)",
    "Atmosfera (FX)",
    "Brilho (FX)",
    "Duendes (FX)",
    "Ecos (FX)",
    "Ficção (FX)",
    "Sitar",
    "Banjo",
    "Shamisen",
    "Koto",
    "Kalimba",
    "Gaita de Foles",
    "Rabeca",
    "Shanai",
    "Sinos Tilintantes",
    "Agogô",
    "Tambores de Aço",
    "Bloco de Madeira",
    "Tambor Taiko",
    "Tom Melódico",
    "Tambor Sintético",
    "Prato Reverso",
    "Traste de Violão",
    "Respiração",
    "Mar",
    "Canto de Pássaro",
    "Telefone",
    "Helicóptero",
    "Aplausos",
    "Tiro",
)

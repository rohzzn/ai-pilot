"""Registry of per-clinic rule modules."""
import importlib

CLINIC_MODULES = {
    'C01': 'clinicsched.rules.clinic_01_pulmonary',
    'C02': 'clinicsched.rules.clinic_02_cardiology',
    'C03': 'clinicsched.rules.clinic_03_gastroenterology',
    'C04': 'clinicsched.rules.clinic_04_neurology',
    'C05': 'clinicsched.rules.clinic_05_endocrinology',
    'C06': 'clinicsched.rules.clinic_06_orthopaedics',
    'C07': 'clinicsched.rules.clinic_07_dermatology',
    'C08': 'clinicsched.rules.clinic_08_allergy',
    'C09': 'clinicsched.rules.clinic_09_urgent_care_liberty',
    'C10': 'clinicsched.rules.clinic_10_urgent_care_anderson',
    'C11': 'clinicsched.rules.clinic_11_primary_care_eastgate',
    'C12': 'clinicsched.rules.clinic_12_behavioral_health',
    'C13': 'clinicsched.rules.clinic_13_developmental_pediatrics',
    'C14': 'clinicsched.rules.clinic_14_hematology',
    'C15': 'clinicsched.rules.clinic_15_infectious_disease',
    'C16': 'clinicsched.rules.clinic_16_nephrology',
    'C17': 'clinicsched.rules.clinic_17_otolaryngology',
    'C18': 'clinicsched.rules.clinic_18_ophthalmology',
    'C19': 'clinicsched.rules.clinic_19_rheumatology',
    'C20': 'clinicsched.rules.clinic_20_sleep_medicine',
    'C21': 'clinicsched.rules.clinic_21_sports_medicine',
    'C22': 'clinicsched.rules.clinic_22_urology',
    'C23': 'clinicsched.rules.clinic_23_adolescent_medicine',
    'C24': 'clinicsched.rules.clinic_24_feeding_program',
    'C25': 'clinicsched.rules.clinic_25_genetics',
    'C26': 'clinicsched.rules.clinic_26_plastic_surgery',
    'C27': 'clinicsched.rules.clinic_27_general_surgery',
    'C28': 'clinicsched.rules.clinic_28_audiology',
    'C29': 'clinicsched.rules.clinic_29_speech_therapy',
    'C30': 'clinicsched.rules.clinic_30_physical_therapy',
    'C31': 'clinicsched.rules.clinic_31_occupational_therapy',
    'C32': 'clinicsched.rules.clinic_32_dental',
    'C33': 'clinicsched.rules.clinic_33_teen_health_center',
    'C34': 'clinicsched.rules.clinic_34_complex_care',
    'C35': 'clinicsched.rules.clinic_35_sickle_cell_center',
    'C36': 'clinicsched.rules.clinic_36_primary_care_liberty',
    'C37': 'clinicsched.rules.clinic_37_primary_care_anderson',
    'C38': 'clinicsched.rules.clinic_38_primary_care_westside',
    'C39': 'clinicsched.rules.clinic_39_urgent_care_fairfield',
    'C40': 'clinicsched.rules.clinic_40_eastgate_pediatrics',
}


def load(clinic_id):
    return importlib.import_module(CLINIC_MODULES[clinic_id])

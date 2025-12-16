from abc import ABC, abstractmethod
from typing import List
from dataclasses import dataclass

# Asumsi Model Data Mahasiswa dan Mata Kuliah
@dataclass
class Student:
    name: str
    current_sks: int
    prerequisites_met: bool
    schedule: List[str] # Daftar kode jadwal, misal ['Senin_08.00', 'Selasa_10.00']

@dataclass
class Course:
    code: str
    sks: int
    prerequisite_needed: bool
    schedule_code: str

# ----------------------------------------------------
# 2. Implementasi DIP/OCP: Abstraksi dan Kelas Konkrit
# ----------------------------------------------------

class IValidationRule(ABC):
    """
    Abstraksi (Kontrak) untuk semua aturan validasi.
    Mematuhi DIP (Dependency Inversion Principle) dan OCP.
    """
    @abstractmethod
    def validate(self, student: Student, course: Course) -> bool:
        """Mengembalikan True jika valid, False jika gagal."""
        pass

class SksLimitRule(IValidationRule):
    """Kelas Konkrit untuk Validasi Batas SKS."""
    MAX_SKS = 24

    def validate(self, student: Student, course: Course) -> bool:
        if student.current_sks + course.sks > self.MAX_SKS:
            print(f"❌ GAGAL SKS: {student.name} melampaui batas SKS ({student.current_sks + course.sks} dari {self.MAX_SKS}).")
            return False
        return True

class PrerequisiteRule(IValidationRule):
    """Kelas Konkrit untuk Validasi Prasyarat."""
    def validate(self, student: Student, course: Course) -> bool:
        if course.prerequisite_needed and not student.prerequisites_met:
            print(f"❌ GAGAL PRASYARAT: {student.name} belum memenuhi prasyarat untuk {course.code}.")
            return False
        return True

# ----------------------------------------------------
# 3. Implementasi SRP: Kelas Koordinator
# ----------------------------------------------------

class RegistrationService:
    """
    Kelas Koordinator (Mematuhi SRP).
    Hanya bertanggung jawab mengoordinasi dan menjalankan list validasi.
    """
    # Dependency Injection (DIP): Menerima list abstraksi IValidationRule
    def __init__(self, validation_rules: List[IValidationRule]):
        self.validation_rules = validation_rules

    def register_course(self, student: Student, course: Course) -> bool:
        print(f"\n--- Memulai Pendaftaran {course.code} untuk {student.name} ---")

        for rule in self.validation_rules:
            # Delegasi (SRP): Menyerahkan tugas validasi ke objek Rule
            if not rule.validate(student, course):
                print(f"⛔ Pendaftaran dibatalkan.")
                return False

        # Jika semua validasi sukses
        student.current_sks += course.sks
        student.schedule.append(course.schedule_code)
        print(f"✅ Pendaftaran {course.code} berhasil!")
        return True

# ----------------------------------------------------
# 4. Challenge (Pembuktian OCP): Rule Baru
# ----------------------------------------------------

class JadwalBentrokRule(IValidationRule):
    """
    Rule baru, ditambahkan tanpa mengubah RegistrationService.
    Pembuktian OCP (Open/Closed Principle).
    """
    def validate(self, student: Student, course: Course) -> bool:
        if course.schedule_code in student.schedule:
            print(f"❌ GAGAL BENTROK: Jadwal {course.schedule_code} bentrok dengan jadwal {student.name} saat ini.")
            return False
        return True

# ----------------------------------------------------
# DEMO PROGRAM UTAMA
# ----------------------------------------------------

# Data Uji
student_andi = Student("Andi", current_sks=15, prerequisites_met=True, schedule=['Selasa_10.00', 'Rabu_13.00'])
student_budi = Student("Budi", current_sks=22, prerequisites_met=False, schedule=['Jumat_08.00'])

course_pbo = Course("PBO", sks=3, prerequisite_needed=False, schedule_code='Senin_08.00')
course_pweb = Course("Pweb", sks=4, prerequisite_needed=True, schedule_code='Selasa_10.00') # Bentrok & SKS berlebihan untuk Budi
course_statis = Course("Statis", sks=3, prerequisite_needed=True, schedule_code='Selasa_14.00')


# Skenario 1: Andi (Sukses Murni)
# Setup List Aturan Awal (SKS dan Prasyarat)
initial_rules = [
    SksLimitRule(),
    PrerequisiteRule()
]

# Inject Dependency ke Service
reg_service_andi = RegistrationService(validation_rules=initial_rules)
reg_service_andi.register_course(student_andi, course_pbo)

# ----------------------------------------------------
# Pembuktian OCP: Menambahkan Aturan Bentrok (Tanpa Mengubah RegistrationService)
# ----------------------------------------------------

# Skenario 2: Budi (Gagal karena Prasyarat dan SKS)
# Setup List Aturan BARU, termasuk JadwalBentrokRule
ocp_rules = [
    SksLimitRule(),
    PrerequisiteRule(),
    JadwalBentrokRule() # Aturan baru ditambahkan DI SINI
]

# Inject Dependency BARU ke Service
reg_service_budi = RegistrationService(validation_rules=ocp_rules)

# Uji Gagal Bentrok (ML memiliki jadwal 'Selasa_10.00' yang sudah dimiliki Andi)
reg_service_budi.register_course(student_andi, course_pweb)

# Uji Gagal SKS (Budi: 22 + 4 = 26 SKS)
reg_service_budi.register_course(student_budi, course_pweb)

# Uji Gagal Prasyarat (Budi belum memenuhi prasyarat Algeo)
reg_service_budi.register_course(student_budi, course_statis)

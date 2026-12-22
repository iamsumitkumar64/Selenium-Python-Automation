from enum import Enum

class SurveyType(str, Enum):
    SSTP = "Student satisfaction with teacher performance (SSTP)"
    SSAC = "Student satisfaction with the content of the subject (SSAC)"
    INTERNSHIPS = "Internships (INTERNSHIPS)"
    MOBILITY = "Mobility (MOBILITY)"
    TEACHING_STAFF = "Teaching Staff (TEACHING_STAFF)"
    ADMINISTRATIVE_STAFF = "Administrative Staff (ADMINISTRATIVE_STAFF)"
    STUDENTS = "Students (STUDENTS)"
    EMPLOYEES = "Employees (EMPLOYEES)"
    GRADUATES = "Graduates (GRADUATES)"
    QUALITY_OF_TEACHING = "Quality Of Teaching (QUALITY_OF_TEACHING)"
    CAREER_GUIDANCE = "Career Guidance (CAREER_GUIDANCE)"

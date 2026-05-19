from rest_framework.exceptions import APIException


class CustomValidationError(APIException):
    status_code = 400
    default_detail = 'Validation error occurred'
    default_code = 'validation_error'


class DuplicateMappingError(APIException):
    status_code = 400
    default_detail = 'This patient-doctor mapping already exists'
    default_code = 'duplicate_mapping'


class InvalidPatientError(APIException):
    status_code = 404
    default_detail = 'Patient not found or not accessible'
    default_code = 'invalid_patient'


class InvalidDoctorError(APIException):
    status_code = 404
    default_detail = 'Doctor not found'
    default_code = 'invalid_doctor'

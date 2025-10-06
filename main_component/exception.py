import sys

def getError(e,ed):
    _,_, det = ed.exc_info()
    file_name = det.tb_frame.f_code.co_filename
    line_number = det.tb_lineno
    return f'The error is {e} at line no {line_number} in file {file_name}'


class RaiseException(Exception):
    def __init__(self, error, error_detail: sys):
        self.error_det = getError(error, error_detail)
 
    def __str__(self):
        return self.error_det
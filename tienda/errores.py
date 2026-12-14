# Manejo centralizado de errores.

import traceback

from flask import jsonify
from werkzeug.exceptions import HTTPException


def registrar_errores(app):
  @app.errorhandler(HTTPException)
  def error_http(e):
    # Errores del cliente (400, 404, 405...): mensaje generico y su codigo real.
    return jsonify(error=e.name), e.code
  
  @app.errorhandler(Exception)
  def error_interno(e):
    # El detalle se queda en el registro del servidor, nunca en la respuesta.
    app.logger.exception("Error no controlado")
    return jsonify(error="Error interno del servidor"), 500
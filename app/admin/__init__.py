from flask import Flask, current_app

from flask import Blueprint

admin = Blueprint('admin', __name__)

from . import routes
{\rtf1\ansi\ansicpg1252\cocoartf2867
\cocoatextscaling0\cocoaplatform0{\fonttbl\f0\fswiss\fcharset0 Helvetica;\f1\fmodern\fcharset0 CourierNewPSMT;}
{\colortbl;\red255\green255\blue255;\red0\green0\blue0;}
{\*\expandedcolortbl;;\cssrgb\c0\c0\c0;}
\paperw11900\paperh16840\margl1440\margr1440\vieww12480\viewh9600\viewkind0
\deftab720
\pard\pardeftab720\li943\fi-944\partightenfactor0

\f0\fs26\fsmilli13333 \cf2 \expnd0\expndtw0\kerning0
\
\pard\pardeftab720\partightenfactor0

\f1 \cf2 from flask import Flask, request, jsonify\
from datetime import datetime\
import pytz\
\'a0\
app = Flask(__name__)\
\'a0\
@app.route('/api/info')\
def get_info():\
 \'a0 \'a0# 1. R\'e9cup\'e9rer les param\'e8tres d'URL (ou valeurs par d\'e9faut)\
 \'a0 \'a0nom_event = request.args.get('nom', 'Libre')\
 \'a0 \'a0numero_salle = request.args.get('salle', 'Accueil')\
 \'a0 \'a0\
 \'a0 \'a0# 2. Gestion de l'heure et la date (Zone Europe/Paris)\
 \'a0 \'a0timezone = pytz.timezone('Europe/Paris')\
 \'a0 \'a0maintenant = datetime.now(timezone)\
 \'a0 \'a0\
 \'a0 \'a0heure_fmt = maintenant.strftime("%H:%M")\
 \'a0 \'a0date_fmt = maintenant.strftime("%d/%m/%Y")\
 \'a0 \'a0\
 \'a0 \'a0# 3. Renvoyer le JSON pour le TRMNL\
 \'a0 \'a0return jsonify(\{\
 \'a0 \'a0 \'a0 \'a0"heure": heure_fmt,\
 \'a0 \'a0 \'a0 \'a0"date": date_fmt,\
 \'a0 \'a0 \'a0 \'a0"nom": nom_event,\
 \'a0 \'a0 \'a0 \'a0"salle": numero_salle\
 \'a0 \'a0\})\
\'a0\
# N\'e9cessaire pour Vercel\
if __name__ == '__main__':\
 \'a0 \'a0app.run()\
}
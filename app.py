from flask import Flask, request, render_template, session, make_response, jsonify, url_for
from uuid import uuid4
from datetime import timedelta

from data.py.queryDB import queryDB

app = Flask(__name__, static_folder = 'data')
app.config['SECRET_KEY'] = 'AMRSONPL'
app.config['PERMANENT_SESSION_LIFETIME'] = timedelta(minutes = 5)

env = 'prod' # prod/dev

# Class Instances Per User
# each user session gets its own class instances which we store here against a unique userID
cipu = {}
def session_handler(session):
    if 'user' not in session:
        session['user'] = str(uuid4().hex)

    try:
        curr_sess = cipu[session['user']]
        return curr_sess
    except:
        cipu[session['user']] = {
            'active_item': None
        }
        return cipu[session['user']]

@app.route('/')
def home():
    character = session_handler(session)

    return render_template(
        'index.html',
        active_item = None if character['active_item'] is None else character['active_item'].to_display(),
        static_url = url_for('static', filename = '') if env == 'dev' else 'https://lotro-csp-icons.pages.dev'
    )

@app.route('/search_items', methods=['POST'])
def search_items():
    if request.form.get('item_name') == '':
            return []

    search_res_list = queryDB(
        item_name = request.form.get('item_name'),
        item_id = request.form.get('item_id'),
        item_type = request.form.get('item_type'),
        item_slot = request.form.get('item_slot')
    )

    return make_response(
        jsonify([search_res.to_display() for search_res in search_res_list]),
        200
    )

@app.route('/active_item', methods = ['GET'])
def get_active_item():
    character = session_handler(session)
    return make_response(
        jsonify(character['active_item'].to_display() if character['active_item'] is not None else {}),
        200
    )

@app.route('/active_item', methods = ['PUT'])
def set_active_item():
    character = session_handler(session)

    req = request.get_json()

    print(req)

    character['active_item'] = queryDB(item_id = req['id'])[0]

    return make_response(
        jsonify(character['active_item'].to_display()),
        200
    )

@app.route('/active_item/essence', methods = ['PATCH'])
def config_active_item_essences():
    character = session_handler(session)

    if character['active_item'] is None:
        return make_response(
            jsonify({}),
            404
        )

    req = request.get_json()

    # removing an essence
    if req['id'] is None:
        character['active_item'].itemessences[req['slot_type']][int(req['slot_idx'])].removeEssence()
        return character['active_item'].to_display()

    ess = queryDB(item_id = req['id'])[0]

    character['active_item'].itemessences[req['slot_type']][int(req['slot_idx'])].addEssence(ess)

    return character['active_item'].to_display()

if __name__ == '__main__':
    app.run(
        host = '0.0.0.0',
        port = 5000,
        debug = True if env == 'dev' else False
    )
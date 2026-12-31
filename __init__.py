# import the main window object (mw) from aqt
from aqt import mw, gui_hooks
from aqt.utils import qconnect
# import all of the Qt GUI library
from aqt.qt import *

config = mw.addonManager.getConfig(__name__)

def on_answer(reviewer, card, ease):
    if ease != 1:
        return
    
    again_count = mw.col.db.scalar("""
        SELECT COUNT(*)
        FROM revlog
        WHERE cid = ? AND ease = 1
    """, card.id)
    
    if again_count >= config["again_threshold"]:
        note = card.note()
        note.add_tag("again_plus")
        note.flush()

gui_hooks.reviewer_did_answer_card.append(on_answer)

def change_threshold():
    current_threshold = config["again_threshold"]

    new_threshold, accepted = QInputDialog.getInt(
        mw,
        "Again Tracker Settings",
        "Again presses required before tagging:",
        current_threshold,
        1,
        9999
    )

    if accepted:
        config["again_threshold"] = new_threshold
        mw.addonManager.writeConfig(__name__, config)

action = QAction("Again Tracker Options...", mw)
qconnect(action.triggered, change_threshold)
# and add it to the tools menu
mw.form.menuTools.addAction(action)
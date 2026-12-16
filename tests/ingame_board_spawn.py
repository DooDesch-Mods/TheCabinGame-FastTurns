"""
In-game check: the FastTurns board overlay matches the installed game build, the board spawns, a solo round
starts and the host turn speed reaches the board.

    python mods/CabinFastTurns/repository/tests/ingame_board_spawn.py [--src FastTurns=<worktree>/repository]

The overlay replaces GameBoard_BP. Built from an older game build it rolls the board back, and on build
27421279 the game then fails to spawn the board. The container must carry the board functions that build
27421279 added, and the running board class must expose them next to the speed multicast.
"""
import argparse
import sys
import time
from pathlib import Path

# The workspace root holds Workspace/tools/cabin; found by walking up so worktree checkouts work too.
ROOT = next(p for p in Path(__file__).resolve().parents if (p / "Workspace/tools/cabin/check.py").exists())
REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "Workspace/tools/cabin"))
from check import Run  # noqa: E402

BOARD = "/Game/CabinGameContent/BoardGameStuff/Board/GameBoard_BP.GameBoard_BP_C"
# Board functions that game build 27421279 added; an overlay from 26649725 lacks them.
BUILD_FUNCTIONS = ["PlayerDisconnect_E", "CurrentlyInTurn_E", "All6CluesBingo_E"]

def lua_list(names):
    return "{" + ",".join('"%s"' % n for n in names) + "}"


CLASS = """
local out={}
for _,name in ipairs(%s) do
  local f=StaticFindObject(%r .. ":" .. name)
  out[name]=f~=nil and f:IsValid()
end
return out
"""

BOARD_STATE = """
local boards={}
for _,b in ipairs(FindAllOf("GameBoard_BP_C") or {}) do
  if b:IsValid() and not b:GetFullName():find("Default__") then
    local pawn=cabin.ctx().pc.Pawn
    boards[#boards+1]={name=b:GetFullName(), started=b.GameStarted==true,
      local_current=b.CurrentPlayerTurn~=nil and b.CurrentPlayerTurn:IsValid() and pawn~=nil and b.CurrentPlayerTurn:GetAddress()==pawn:GetAddress()}
  end
end
return boards
"""


def until(read, ok, timeout, every=0.5):
    end, value = time.time() + timeout, None
    while time.time() < end:
        value = read()
        if ok(value):
            return value
        time.sleep(every)
    return value


def turn_ready(run):
    flags = (run.g.op("table_state").get("observed") or {}).get("pawn_flags") or {}
    return flags.get("IsCurrentTurn") is True and flags.get("IsInTurn") is False and flags.get("FinishSittingCanStartTurn") is True \
        and not flags.get("TTurnTransition")


def play_turn(run, number):
    """Begin a turn, draw and accept a card; a room card is dropped on the map. Returns the seconds from the
    drop until the next turn can begin, or None when the card was not a room card."""
    until(lambda: turn_ready(run), bool, 30)
    run.g.op("table_begin_turn")
    time.sleep(1.5)
    run.g.op("card_draw")
    time.sleep(3)
    accepted = run.g.op("card_accept_draw")
    room = "/RoomCards/" in str(accepted)
    run.note("turn %d card: %s" % (number, "room card" if room else "not a room card"))
    if not room:
        ended = until(lambda: turn_ready(run), bool, 60)
        run.check("turn %d ended" % number, ended, "")
        return None
    time.sleep(2)
    run.g.op("room_aim_empty_first")
    time.sleep(0.5)
    run.g.op("room_drop_snapped")
    dropped = time.time()
    time.sleep(1)
    ended = until(lambda: turn_ready(run), bool, 30, every=0.25)
    elapsed = time.time() - dropped
    run.check("turn %d: room card dropped and turn ended" % number, ended, "%.1fs" % elapsed)
    return elapsed if ended else None


def container():
    # retoc writes the container uncompressed, so the board name map is readable in the .ucas.
    data = (REPO / "Paks/CabinFastTurns_P.ucas").read_bytes()
    missing = [n for n in BUILD_FUNCTIONS + ["CabinFastTurnsSpeed_MC"] if n.encode() not in data]
    return not missing, "missing in CabinFastTurns_P.ucas: %s" % missing if missing else "all names present"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--src", action="append")
    parser.add_argument("--keep", action="store_true")
    args = parser.parse_args()
    ok, detail = container()
    run = Run.up(mods="FastTurns", go="seated", src=args.src)
    run.begin("board overlay")
    run.check("container: board carries build 27421279 functions and speed multicast", ok, detail)
    names = run.g.lua(CLASS % (lua_list(BUILD_FUNCTIONS + ["CabinFastTurnsSpeed_MC"]), BOARD))
    run.check("running board class: build functions and speed multicast present", all(names.values()), names)

    run.begin("round start")
    boards = until(lambda: run.g.lua(BOARD_STATE) or [], lambda b: len(b) == 1 and b[0]["local_current"], 60)
    run.check("board spawned (one GameBoard_BP)", len(boards) == 1, boards)
    run.check("board gave the first turn to the local player", bool(boards) and boards[0]["local_current"], boards)

    # The host speed freezes at the first SetCurrentPlayerTurn after the round starts, i.e. when the first
    # turn ends, so turn 1 runs at native speed and turn 2 at the host speed.
    first = play_turn(run, 1)
    line = run.wait_line(0, r"\[CabinFastTurns\].*round host speed received: 2", 20)
    run.check("host speed 2 reached the board after turn 1", line is not None, (line or "no speed line")[-160:])
    boards = run.g.lua(BOARD_STATE) or []
    run.check("round marked started after turn 1", bool(boards) and boards[0]["started"], boards)
    second = play_turn(run, 2)
    if first is not None and second is not None:
        run.check("turn 2 ends faster at speed 2 than turn 1 at native speed", second < first * 0.75,
                  "drop to next turn: turn 1 %.1fs, turn 2 %.1fs" % (first, second))
    else:
        run.note("turn end timing not compared: a drawn card was not a room card (turn 1 %s, turn 2 %s)" % (first, second))
    run.check("game still answers", run.g.lua("return 1") == 1)
    run.check("no Lua errors", not run.g.errors(), run.g.errors()[:3])
    return run.finish(keep=args.keep)


if __name__ == "__main__":
    sys.exit(main())

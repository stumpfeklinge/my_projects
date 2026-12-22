from pathlib import Path
from typing import Literal
from uuid import UUID, uuid4

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

from backbone.game import Game


app = FastAPI(title='Крестики-нолики')
app.add_middleware(
    CORSMiddleware,
    allow_origins=['http://localhost:5173', 'http://127.0.0.1:5173'],
    allow_methods=['GET', 'POST'],
    allow_headers=['Content-Type'],
)

games: dict[UUID, Game] = {}


class Move(BaseModel):
    row: int = Field(ge=0, le=2, strict=True)
    col: int = Field(ge=0, le=2, strict=True)


class GameState(BaseModel):
    id: UUID
    board: list[list[str]]
    status: Literal['in_progress', 'won', 'draw']
    next_mark: Literal['X', 'O'] | None
    winner: Literal['X', 'O'] | None


def find_game(game_id: UUID) -> Game:
    game = games.get(game_id)
    if game is None:
        raise HTTPException(status_code=404, detail='Партия не найдена.')
    return game


def game_state(game_id: UUID, game: Game) -> GameState:
    return GameState(
        id=game_id,
        board=game.board.field,
        status=game.status,
        next_mark=game.current_mark if game.status == 'in_progress' else None,
        winner=game.winner,
    )


@app.post('/games', status_code=201)
async def create_game() -> GameState:
    game_id = uuid4()
    game = Game()
    games[game_id] = game
    return game_state(game_id, game)


@app.get('/games/{game_id}')
async def get_game(game_id: UUID) -> GameState:
    return game_state(game_id, find_game(game_id))


@app.post('/games/{game_id}/moves')
async def make_move(game_id: UUID, move: Move) -> GameState:
    game = find_game(game_id)
    try:
        game.play(move.row, move.col)
    except ValueError as error:
        raise HTTPException(status_code=409, detail=str(error)) from error
    return game_state(game_id, game)


frontend_dir = Path(__file__).resolve().parent.parent / 'frontend'
app.mount('/', StaticFiles(directory=frontend_dir, html=True), name='frontend')

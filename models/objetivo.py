from sqlite3 import Cursor
from models.database import Database
from typing import Any, Optional, Self


class Objetivo:
    """
        Classe para representar o objetivo, com métodos para salvar, obter, excluir, atualizar e concluir um objetivo em um banco de dados usando a classe `Database`.
    """
    def __init__(self: Self, titulo_objetivo: Optional[str], id_objetivo: Optional[int] = None, status_objetivo: Optional[str] = "Pendente", tipo_objetivo: Optional[str] = None) -> None:
        self.titulo_objetivo: Optional[str] = titulo_objetivo
        self.id_objetivo: Optional[int] = id_objetivo
        self.status_objetivo: Optional[str] = status_objetivo
        self.tipo_objetivo: Optional[str] = tipo_objetivo

    def salvar_objetivo(self: Self) -> None:
        with Database() as db:
            query: str = "INSERT INTO objetivos (titulo_objetivo, status_objetivo, tipo_objetivo) VALUES (?, ?, ?);"
            params: tuple = (self.titulo_objetivo, self.status_objetivo, self.tipo_objetivo)
            db.executar(query, params)

    @classmethod
    def id(cls, id: int):
        with Database() as db:
            query: str = 'SELECT titulo_objetivo, status_objetivo, tipo_objetivo FROM objetivos WHERE id = ?;'
            params: tuple = (id,)
            resultado: list[Any] = db.buscar_tudo(query, params)

        

            [[titulo, status, tipo]] = resultado

        return cls(id_objetivo=id, titulo_objetivo=titulo, status_objetivo=status, tipo_objetivo=tipo)

    @classmethod
    def obter_objetivos(cls) -> list[Self]:
        with Database() as db:
            query: str = 'SELECT titulo_objetivo, id, status_objetivo, tipo_objetivo FROM objetivos;'
            resultados: list[Any] = db.buscar_tudo(query)
            objetivos: list[Self] = [cls(titulo, id, status) for titulo, id, status, tipo in resultados]
            return objetivos
       
    def excluir_objetivo(self) -> Cursor:
        with Database() as db:
            query: str = 'DELETE FROM objetivos WHERE id = ?'
            params: tuple = (self.id_objetivo,)
            resultado: Cursor = db.executar(query, params)
            return resultado
       
    def atualizar_objetivo(self):
        with Database() as db:
            query: str = 'UPDATE objetivos SET titulo_objetivo = ?, status_objetivo = ? WHERE id = ?;'
            params: tuple = (self.titulo_objetivo, self.status_objetivo, self.id_objetivo)
            resultado: Cursor = db.executar(query, params)
            return resultado

    def concluir_objetivo(self):
        with Database() as db:
            query: str = 'UPDATE objetivos SET status_objetivo = ? WHERE id = ?;'
            params: tuple = ("Concluído", self.id_objetivo)
            resultado: Cursor = db.executar(query, params)
            return resultado
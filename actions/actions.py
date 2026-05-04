from typing import Any, Text, Dict, List

from rasa_sdk import Action, Tracker
from rasa_sdk.executor import CollectingDispatcher


class ActionRecomendarFilme(Action):
    def name(self) -> Text:
        return "action_recomendar_filme"
    
    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        
        genero = tracker.get_slot("genero")
        
        if not genero:
            dispatcher.utter_message(text="Não entendi o gênero. Pode repetir?")
            return []
        
        filmes = self.obter_recomendacoes(genero)
        
        if filmes:
            dispatcher.utter_message(text=f"Para o gênero {genero}, recomendo: {', '.join(filmes)}")
        else:
            dispatcher.utter_message(text="Desculpe, não encontrei recomendações para esse gênero.")
            
        return []
    
    def obter_recomendacoes(self, genero: Text) -> List[Text]:
        filmes_por_genero = {
            "comédia": ["Se Beber, Não Case!", "Gente Grande", "Gente Grande 2"],
            "ação": ["Mad Max: Estrada da Fúria", "John Wick", "Rambo"],
            "drama": ["A Lista de Schindler", "O Poderoso Chefão", "Sniper Americano"],
            "suspense": ["Psicose", "O Silêncio dos Inocentes", "Seven - Os Sete Crimes Capitais"],
            "terror": ["O Iluminado", "Invocação do Mal", "Hereditário"],
            "romance": ["Um Lugar Chamado Notting Hill", "Orgulho e Preconceito", "A Culpa é das Estrelas"],
            "ficção científica": ["Interestelar", "Blade Runner 2049", "A Chegada"],
            "documentario": ["A 13° Emenda", "Planeta Terra", "Free Solo"],
            "musical": ["La La Land: Cantando Estações", "Os Miseráveis", "Hamilton"],
            "animação": ["Toy Story", "Soul", "Your Name."],
            "gospel": ["A Forja", "O Peregrino", "Paulo"]
        }
        
        return filmes_por_genero.get(genero.lower(), [])
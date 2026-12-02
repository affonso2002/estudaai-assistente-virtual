"""Testes automatizados básicos da recuperação e do fallback do EstudaAí."""

import unittest

from src.assistant import answer_question, load_knowledge_base, retrieve_documents


class EstudaAiTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.knowledge_base = load_knowledge_base()

    def test_retrieves_pomodoro(self):
        results = retrieve_documents("O que é a técnica Pomodoro?", self.knowledge_base)
        self.assertTrue(results)
        self.assertEqual(results[0]["id"], "pomodoro")

    def test_retrieves_spaced_revision(self):
        results = retrieve_documents("Como funciona a revisão espaçada?", self.knowledge_base)
        self.assertTrue(results)
        self.assertEqual(results[0]["id"], "revisao-espacada")

    def test_retrieves_active_recall(self):
        results = retrieve_documents("Como memorizar melhor usando perguntas e flashcards?", self.knowledge_base)
        self.assertTrue(results)
        self.assertEqual(results[0]["id"], "aprendizagem-ativa")

    def test_retrieves_planning(self):
        results = retrieve_documents("Como montar uma rotina e um cronograma de estudos?", self.knowledge_base)
        self.assertTrue(results)
        self.assertEqual(results[0]["id"], "planejamento")

    def test_retrieves_procrastination(self):
        results = retrieve_documents("Estou procrastinando e não consigo começar a estudar", self.knowledge_base)
        self.assertTrue(results)
        self.assertEqual(results[0]["id"], "procrastinacao")

    def test_retrieves_exam_preparation(self):
        results = retrieve_documents("Como me preparar para uma prova com simulados?", self.knowledge_base)
        self.assertTrue(results)
        self.assertEqual(results[0]["id"], "preparacao-prova")

    def test_unknown_topic_has_no_retrieval(self):
        results = retrieve_documents("Qual a previsão do tempo para amanhã?", self.knowledge_base)
        self.assertEqual(results, [])

    def test_unknown_topic_returns_safe_fallback(self):
        result = answer_question("Qual a previsão do tempo para amanhã?", knowledge_base=self.knowledge_base)
        self.assertEqual(result["sources"], [])
        self.assertIn("Não encontrei informação suficiente", result["answer"])

    def test_supported_answer_includes_sources(self):
        result = answer_question("Como funciona a revisão espaçada?", knowledge_base=self.knowledge_base)
        self.assertTrue(result["sources"])
        self.assertIn("revisão", result["answer"].lower())


if __name__ == "__main__":
    unittest.main(verbosity=2)

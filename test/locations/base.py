class Location:
    def __init__(self, game):
        self.game = game   # доступ к screen, player, config и т.д.

    def enter(self):
        """Вызывается один раз при входе в локацию"""
        pass

    def update(self, keys, events):
        """Логика локации"""
        pass

    def draw(self):
        """Отрисовка"""
        pass

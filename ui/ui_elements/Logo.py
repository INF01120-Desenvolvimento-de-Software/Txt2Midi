from pathlib import Path
import pygame


class Logo:
    def __init__(self, image_path, center_x, top_y, max_width=None):
        resolved_path = Path(image_path)
        if not resolved_path.is_absolute():
            project_root = Path(__file__).resolve().parents[2]
            resolved_path = project_root / resolved_path

        image = pygame.image.load(str(resolved_path)).convert_alpha()
        if max_width is not None and image.get_width() > max_width:
            ratio = max_width / image.get_width()
            new_size = (max_width, int(image.get_height() * ratio))
            image = pygame.transform.scale(image, new_size)

        self.image = image
        self.rect = self.image.get_rect(centerx=center_x, top=top_y)
        self.visible = True

    def set_center_x(self, center_x):
        self.rect.centerx = center_x

    def draw(self, surface):
        if not self.visible:
            return
        surface.blit(self.image, self.rect)
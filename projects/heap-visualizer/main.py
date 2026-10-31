# pygame max heap visualizer

import pygame
import math
import random
from max_heap import MaxHeap

WIDTH = 800
HEIGHT = 600
FPS = 60

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BLUE = (72, 202, 228)
RED = (255, 140, 105)
GRAY = (210, 210, 210)

NODE_RADIUS = 25
VERTICAL_SPACING = 80
TOP_MARGIN = 60
SIGNATURE = "made by Alberto Cisneros Salinas :p"


def make_default_heap():
    h = AnimatedHeap()
    for val in [10, 4, 15]:
        h.heap.insert(val)
    return h


def get_level(i):
    # level of a node (root is 0)
    if i < 0:
        return 0
    return int(math.log2(i + 1))


def get_node_position(i, width):
    # (x, y) position for index i across the given width
    level = get_level(i)

    nodes_at_level = 2**level
    pos_in_level = i - (2**level - 1)
    segment_width = width / (nodes_at_level + 1)
    x = segment_width * (pos_in_level + 1)
    y = TOP_MARGIN + level * VERTICAL_SPACING

    return (x, y)


def draw_heap(screen, font, heap_array, animated_nodes=None):
    if animated_nodes is None:
        animated_nodes = {}

    positions = {}
    for i in range(len(heap_array)):
        if i in animated_nodes:
            positions[i] = animated_nodes[i]
        else:
            positions[i] = get_node_position(i, WIDTH)

    for i in range(len(heap_array)):
        left_child = 2 * i + 1
        right_child = 2 * i + 2

        if left_child < len(heap_array):
            pygame.draw.line(screen, GRAY, positions[i], positions[left_child], 2)
        if right_child < len(heap_array):
            pygame.draw.line(screen, GRAY, positions[i], positions[right_child], 2)

    for i in range(len(heap_array)):
        x, y = positions[i]

        color = RED if i in animated_nodes else BLUE

        pygame.draw.circle(screen, color, (int(x), int(y)), NODE_RADIUS)
        pygame.draw.circle(screen, BLACK, (int(x), int(y)), NODE_RADIUS, 2)

        text = font.render(str(heap_array[i]), True, WHITE)
        text_rect = text.get_rect(center=(int(x), int(y)))
        screen.blit(text, text_rect)


class AnimatedHeap:
    def __init__(self):
        self.heap = MaxHeap()
        self.animation_queue = []

    def insert(self, value):
        # insert and record swaps for animation
        self.heap._data.append(value)

        i = len(self.heap._data) - 1
        while i > 0:
            parent_idx = self.heap._parent(i)
            if self.heap._data[i] > self.heap._data[parent_idx]:
                self.animation_queue.append((i, parent_idx))
                self.heap._swap(i, parent_idx)
                i = parent_idx
            else:
                break

    def extract_max(self):
        # extract max and record swaps for animation
        if len(self.heap._data) == 0:
            return None

        if len(self.heap._data) == 1:
            return self.heap._data.pop()

        max_value = self.heap._data[0]

        last_idx = len(self.heap._data) - 1
        self.animation_queue.append((last_idx, 0))
        self.heap._data[0] = self.heap._data.pop()

        i = 0
        while self.heap._has_left_child(i):
            larger_child_idx = self.heap._left_child(i)

            if self.heap._has_right_child(i):
                right_idx = self.heap._right_child(i)
                if self.heap._data[right_idx] > self.heap._data[larger_child_idx]:
                    larger_child_idx = right_idx

            if self.heap._data[i] >= self.heap._data[larger_child_idx]:
                break

            self.animation_queue.append((i, larger_child_idx))
            self.heap._swap(i, larger_child_idx)
            i = larger_child_idx

        return max_value

    def get_array(self):
        return self.heap.get_array()

    def has_animations(self):
        return len(self.animation_queue) > 0

    def pop_animation(self):
        # next swap to animate
        if self.animation_queue:
            return self.animation_queue.pop(0)
        return None


def lerp(a, b, t):
    # linear interpolation between a and b
    return a + (b - a) * t


def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("max heap visualizer")
    clock = pygame.time.Clock()
    font = pygame.font.Font(None, 24)
    small_font = pygame.font.Font(None, 20)

    heap = make_default_heap()

    animating = False
    anim_progress = 0.0
    anim_speed = 0.05
    current_swap = None

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.KEYDOWN:
                if not animating and not heap.has_animations():
                    if event.key == pygame.K_i:
                        val = random.randint(1, 99)
                        heap.insert(val)
                        print(f"insert {val}")

                    elif event.key == pygame.K_e:
                        val = heap.extract_max()
                        if val is not None:
                            print(f"extract {val}")

                    elif event.key == pygame.K_r:
                        heap = make_default_heap()
                        animating = False
                        anim_progress = 0.0
                        current_swap = None
                        print("reset")

        if not animating and heap.has_animations():
            current_swap = heap.pop_animation()
            animating = True
            anim_progress = 0.0

        if animating:
            anim_progress += anim_speed
            if anim_progress >= 1.0:
                animating = False
                current_swap = None

        screen.fill(WHITE)

        heap_array = heap.get_array()

        animated_nodes = {}
        if animating and current_swap:
            idx1, idx2 = current_swap
            pos1 = get_node_position(idx1, WIDTH)
            pos2 = get_node_position(idx2, WIDTH)

            animated_nodes[idx1] = (
                lerp(pos1[0], pos2[0], anim_progress),
                lerp(pos1[1], pos2[1], anim_progress),
            )
            animated_nodes[idx2] = (
                lerp(pos2[0], pos1[0], anim_progress),
                lerp(pos2[1], pos1[1], anim_progress),
            )

        draw_heap(screen, font, heap_array, animated_nodes)

        instructions = ["i - insert random value", "e - extract max", "r - reset"]
        for i, text in enumerate(instructions):
            label = small_font.render(text, True, BLACK)
            screen.blit(label, (10, HEIGHT - 70 + i * 20))

        array_text = f"array: {heap_array}"
        array_label = small_font.render(array_text, True, BLACK)
        screen.blit(array_label, (10, 10))

        sig_label = small_font.render(SIGNATURE, True, BLACK)
        screen.blit(sig_label, (WIDTH - sig_label.get_width() - 10, HEIGHT - 30))

        pygame.display.flip()
        clock.tick(FPS)

    pygame.quit()


if __name__ == "__main__":
    main()

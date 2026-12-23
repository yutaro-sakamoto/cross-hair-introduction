import dataclasses
from typing import List, Tuple, TypeVar
# crosshair: on

def average(numbers: List[float]) -> float:
    '''
    pre: len(numbers) > 0
    post: min(numbers) <= __return__ <= max(numbers)
    '''
    return sum(numbers) / len(numbers)

@dataclasses.dataclass
class ChessPiece:
    x: int
    y: int
    def can_move_to(self, x: int, y: int) -> bool:
        '''
        pre: (0 <= x < 8) and (0 <= y < 8)
        # It's never valid to "move" to your present location:
        post: implies((x, y) == (self.x, self.y), not __return__)
        '''
        raise NotImplementedError

class Rook(ChessPiece):
    def can_move_to(self, x: int, y: int) -> bool:
        return (x == self.x) or (y == self.y)

T = TypeVar('T')

#def connsecutive_pairs(x: List[T]) -> List[Tuple[T, T]]:
#    '''
#    post: False
#    '''
#    return [(x[i], x[i+1]) for i in range(len(x))]

def csv_first_column(lines: List[str]) -> List[str]:
    '''
    pre: all(',' in line for line in lines)
    post: __return__ == [line.split(',')[0] for line in lines]
    '''
    return [line[:line.index(',')] for line in lines]
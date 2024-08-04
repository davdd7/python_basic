# TODO здесь писать код

import random
import os

KARMA = 0
DAY_COUNT = 0


def one_day():
    chs = random.randint(1, 10)

    if chs == 1:
        raise random.choice([KillError('KillError'), DrunkError('DrunkError'),
                             CarCrashError('CarCrashError'),
                             GluttonyError('GluttonyError'), DepressionError('DepressionError')])

    return random.randint(1, 7)


class KillError(Exception):
    pass


class DrunkError(Exception):
    pass


class CarCrashError(Exception):
    pass


class GluttonyError(Exception):
    pass


class DepressionError(Exception):
    pass


with open(os.path.abspath('karma.log'), 'w', encoding='utf-8') as file:
    while KARMA < 500:
        DAY_COUNT += 1
        file.write('День {}: '.format(DAY_COUNT))
        try:
            KARMA += one_day()
            file.write('Карма - {}\n'.format(KARMA))
        except KillError as exc:
            file.write(str(exc) + '\n')
        except DrunkError as exc:
            file.write(str(exc) + '\n')
        except CarCrashError as exc:
            file.write(str(exc) + '\n')
        except GluttonyError as exc:
            file.write(str(exc) + '\n')
        except DepressionError as exc:
            file.write(str(exc) + '\n')


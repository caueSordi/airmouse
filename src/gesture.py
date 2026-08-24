import math


# LANDMARKS

WRIST = 0

THUMB_CMC = 1
THUMB_MCP = 2
THUMB_IP = 3
THUMB_TIP = 4

INDEX_MCP = 5
INDEX_PIP = 6
INDEX_DIP = 7
INDEX_TIP = 8

MIDDLE_MCP = 9
MIDDLE_PIP = 10
MIDDLE_DIP = 11
MIDDLE_TIP = 12

RING_MCP = 13
RING_PIP = 14
RING_DIP = 15
RING_TIP = 16

PINKY_MCP = 17
PINKY_PIP = 18
PINKY_DIP = 19
PINKY_TIP = 20


# FINGER DETECTION

def distance(point1, point2):

    x = point1.x - point2.x
    y = point1.y - point2.y
    z = point1.z - point2.z

    return math.sqrt(
        x * x +
        y * y +
        z * z
    )


def index_up(hand):

    return (
        distance(
            hand[INDEX_TIP],
            hand[WRIST]
        )
        >
        distance(
            hand[INDEX_PIP],
            hand[WRIST]
        )
    )


def middle_up(hand):

    return (
        distance(
            hand[MIDDLE_TIP],
            hand[WRIST]
        )
        >
        distance(
            hand[MIDDLE_PIP],
            hand[WRIST]
        )
    )


def ring_up(hand):

    return (
        distance(
            hand[RING_TIP],
            hand[WRIST]
        )
        >
        distance(
            hand[RING_PIP],
            hand[WRIST]
        )
    )


def pinky_up(hand):

    return (
        distance(
            hand[PINKY_TIP],
            hand[WRIST]
        )
        >
        distance(
            hand[PINKY_PIP],
            hand[WRIST]
        )
    )


def thumb_up(hand):

    # Distance from thumb tip to index MCP

    thumb_distance = distance(
        hand[THUMB_TIP],
        hand[INDEX_MCP]
    )

    # Distance from thumb MCP to index MCP

    base_distance = distance(
        hand[THUMB_MCP],
        hand[INDEX_MCP]
    )

    return thumb_distance > base_distance * 1.2


# GESTURE DETECTION

def detect_gesture(hand):

    index = index_up(hand)
    middle = middle_up(hand)
    ring = ring_up(hand)
    pinky = pinky_up(hand)
    thumb = thumb_up(hand)

    # Distance between index and middle fingertips

    index_middle_distance = distance(
        hand[INDEX_TIP],
        hand[MIDDLE_TIP]
    )

    # finger gun

    # Index + middle + thumb extended

    # Ring + pinky curled

    # Index and middle must be close together

    if (
        thumb
        and index
        and middle
        and not ring
        and not pinky
        and index_middle_distance < 0.10
    ):

        return "FINGER_GUN"

    # peace sign :)

    # Index + middle extended

    # Ring + pinky curled

    # Thumb curled

    # Index and middle must be separated

    if (
        index
        and middle
        and not ring
        and not pinky
        and not thumb
        and index_middle_distance > 0.10
    ):

        return "PEACE"

    # Middle finger

    if (
        middle
        and not index
        and not ring
        and not pinky
        and not thumb
    ):

        return "MIDDLE"

    # Thumb

    if (
        thumb
        and not index
        and not middle
        and not ring
        and not pinky
    ):

        return "THUMB"

    # pointing with index

    if (
        index
        and not middle
        and not ring
        and not pinky
        and not thumb
    ):

        return "INDEX"

    # open hand

    if (
        thumb
        and index
        and middle
        and ring
        and pinky
    ):

        return "OPEN_HAND"

    # fist

    if (
        not thumb
        and not index
        and not middle
        and not ring
        and not pinky
    ):

        return "FIST"

    return "UNKNOWN"
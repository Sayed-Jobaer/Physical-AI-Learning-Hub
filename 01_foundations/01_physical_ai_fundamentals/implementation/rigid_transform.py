"""Demonstrate 3D rigid transforms using homogeneous coordinates.

Convention:
    T_A_from_B maps coordinates expressed in frame B into frame A.
    Points are represented as column vectors.
"""

import numpy as np


def rotation_z(angle_rad: float) -> np.ndarray:
    """Return a right-handed rotation about the z-axis."""
    c = np.cos(angle_rad)
    s = np.sin(angle_rad)
    return np.array(
        [
            [c, -s, 0.0],
            [s,  c, 0.0],
            [0.0, 0.0, 1.0],
        ],
        dtype=float,
    )


def make_transform(rotation: np.ndarray, translation: np.ndarray) -> np.ndarray:
    """Build a 4x4 homogeneous transform from a 3x3 rotation and 3-vector."""
    rotation = np.asarray(rotation, dtype=float)
    translation = np.asarray(translation, dtype=float).reshape(3)

    if rotation.shape != (3, 3):
        raise ValueError("rotation must have shape (3, 3)")
    if not np.allclose(rotation.T @ rotation, np.eye(3), atol=1e-8):
        raise ValueError("rotation must be orthonormal")
    if not np.isclose(np.linalg.det(rotation), 1.0, atol=1e-8):
        raise ValueError("rotation determinant must be +1")

    transform = np.eye(4, dtype=float)
    transform[:3, :3] = rotation
    transform[:3, 3] = translation
    return transform


def transform_point(transform: np.ndarray, point: np.ndarray) -> np.ndarray:
    """Transform a 3D point and return its first three coordinates."""
    transform = np.asarray(transform, dtype=float)
    point = np.asarray(point, dtype=float).reshape(3)

    if transform.shape != (4, 4):
        raise ValueError("transform must have shape (4, 4)")

    point_h = np.append(point, 1.0)
    result_h = transform @ point_h
    return result_h[:3] / result_h[3]


def inverse_rigid_transform(transform: np.ndarray) -> np.ndarray:
    """Compute the inverse of a valid rigid homogeneous transform."""
    transform = np.asarray(transform, dtype=float)
    if transform.shape != (4, 4):
        raise ValueError("transform must have shape (4, 4)")

    rotation = transform[:3, :3]
    translation = transform[:3, 3]

    inverse = np.eye(4, dtype=float)
    inverse[:3, :3] = rotation.T
    inverse[:3, 3] = -rotation.T @ translation
    return inverse


def main() -> None:
    angle = np.deg2rad(90.0)
    rotation = rotation_z(angle)
    translation = np.array([1.0, 2.0, 0.0])

    # T_A_from_B maps coordinates in B to coordinates in A.
    t_a_from_b = make_transform(rotation, translation)
    point_b = np.array([1.0, 0.0, 0.0])

    point_a = transform_point(t_a_from_b, point_b)
    t_b_from_a = inverse_rigid_transform(t_a_from_b)
    recovered_b = transform_point(t_b_from_a, point_a)

    inverse_check = np.allclose(recovered_b, point_b, atol=1e-8)

    print("T_A_from_B:")
    print(t_a_from_b)
    print("Point in frame B:", point_b)
    print("Point in frame A:", np.round(point_a, 6))
    print("Recovered point in frame B:", np.round(recovered_b, 6))
    print("Inverse check passed:", inverse_check)

    assert np.allclose(point_a, [1.0, 3.0, 0.0], atol=1e-8)
    assert inverse_check


if __name__ == "__main__":
    main()

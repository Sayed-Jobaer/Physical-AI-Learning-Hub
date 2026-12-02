# Mathematics — Vectors, Rotations, and Rigid Transforms

This note introduces the minimum 3D mathematics needed to understand camera geometry, point clouds, robot kinematics, and SLAM.

## 1. Vectors and coordinate frames

A 3D point expressed in frame A can be written:

\[
{}^{A}\mathbf{p} =
\begin{bmatrix}
x_A\\y_A\\z_A
\end{bmatrix}
\]

The superscript identifies the frame in which the coordinates are expressed. The same physical point has different numerical coordinates when expressed in different frames.

A vector describes direction and magnitude; a point describes a location relative to a chosen origin. In many robotics calculations both are represented as three-element columns, so context and notation matter.

## 2. Rotation matrices

A rotation matrix in three dimensions is a matrix \(R \in SO(3)\) satisfying:

\[
R^T R = I,\qquad \det(R)=+1
\]

The first condition means its columns (and rows) are orthonormal. The determinant condition excludes reflections.

For a rotation of angle \(\theta\) about the z-axis:

\[
R_z(\theta)=
\begin{bmatrix}
\cos\theta & -\sin\theta & 0\\
\sin\theta & \cos\theta & 0\\
0 & 0 & 1
\end{bmatrix}
\]

Angles in most numerical Python libraries are in radians.

## 3. Translation and rigid transformation

A rigid transform combines rotation and translation:

\[
{}^{A}\mathbf{p} =
{}^{A}R_B\,{}^{B}\mathbf{p} + {}^{A}\mathbf{t}_B
\]

Here, \( {}^{A}R_B \) rotates coordinates from frame B to frame A, and \( {}^{A}\mathbf{t}_B \) is the origin of B expressed in A.

The homogeneous transformation matrix is:

\[
{}^{A}T_B =
\begin{bmatrix}
{}^{A}R_B & {}^{A}\mathbf{t}_B\\
0\ 0\ 0 & 1
\end{bmatrix}
\]

A point is augmented with a fourth coordinate:

\[
{}^{B}\tilde{\mathbf{p}} =
\begin{bmatrix}
x_B\\y_B\\z_B\\1
\end{bmatrix}
\]

Then:

\[
{}^{A}\tilde{\mathbf{p}} = {}^{A}T_B\,{}^{B}\tilde{\mathbf{p}}
\]

The bottom row makes rotation and translation composable through ordinary matrix multiplication.

## 4. Transform composition

Suppose a point is known in frame C, and we need it in frame A through frame B:

\[
{}^{A}T_C = {}^{A}T_B\,{}^{B}T_C
\]

Order matters. Matrix multiplication is not commutative:

\[
T_A T_B \ne T_B T_A
\]

Read the subscripts carefully: the adjacent frame labels should match. The rightmost transform acts first.

## 5. Inverse transform

For a rigid transform:

\[
T =
\begin{bmatrix}
R&t\\0&1
\end{bmatrix}
\quad\Longrightarrow\quad
T^{-1} =
\begin{bmatrix}
R^T&-R^Tt\\0&1
\end{bmatrix}
\]

This works because a rotation matrix is orthonormal, so \(R^{-1}=R^T\).

## 6. A small numerical example

Let frame B be rotated by 90 degrees around the z-axis relative to frame A, and let its origin be translated by (1, 2, 0) in frame A.

A point in B is:

\[
{}^{B}\mathbf{p} =
\begin{bmatrix}
1\\0\\0
\end{bmatrix}
\]

After rotation, the point direction becomes (0, 1, 0). After translation, its coordinates in A are:

\[
{}^{A}\mathbf{p} =
\begin{bmatrix}
1\\3\\0
\end{bmatrix}
\]

The starter script reproduces this calculation and checks the inverse.

## 7. Common mistakes

- Confusing `T_A_from_B` with `T_B_from_A`.
- Applying translation before rotation when the chosen matrix convention says otherwise.
- Mixing degrees and radians.
- Mixing row vectors and column vectors.
- Forgetting that points and direction vectors transform differently: a direction vector has homogeneous fourth coordinate 0, not 1.
- Combining camera, robot, and world coordinates without documenting the frame of every quantity.
- Assuming a mathematically valid transform is calibrated correctly in a real system.

## Further study

After this module, study:
- Euler angles and their singularities.
- Axis-angle representation and the exponential map.
- Quaternions and interpolation.
- SE(3), the group of 3D rigid-body transformations.
- Camera intrinsics, extrinsics, and projection.
- Uncertainty propagation for pose estimates.

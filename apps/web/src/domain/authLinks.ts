/**
 * LO QUE TRAE UN ENLACE DE CORREO AL LLEGAR A SU PÁGINA DE BOTÓN (docs/cuenta.md §5.2; D-12, I-04).
 *
 * Los correos llevan el token en el fragmento (`/verify-email#token=…`, `/reset-password#token=…`), que el
 * navegador no manda al servidor. La página lo lee, lo borra de la barra (`forgetLinkToken`) y no cambia
 * nada hasta que se pulsa.
 *
 * Los enlaces viejos, con el token en la consulta, valieron `LEGACY_LINK_GRACE_DAYS` tras el PR 8 de E4 y
 * los cerró el PR 19 (docs/cuenta.md §18): `?token=` y `?error=` ya no se leen.
 */

/** Lo que dice un enlace de correo: trae su token, o no trae nada. */
export type EmailLink =
  { readonly kind: 'token'; readonly token: string } | { readonly kind: 'none' }

/** Lee el enlace: solo el token del fragmento. La consulta ya no cuenta (PR 19). */
export function readEmailLink(hash: string): EmailLink {
  const fragmento = new URLSearchParams(hash.replace(/^#/, '')).get('token')
  return fragmento ? { kind: 'token', token: fragmento } : { kind: 'none' }
}

/**
 * Borra el token de la barra sin recargar (`history.replaceState`, §5.2): no queda en el historial ni en
 * lo que se copie de la barra. Solo si la dirección lo lleva.
 */
export function forgetLinkToken(loc: Pick<Location, 'pathname' | 'search' | 'hash'>, h: History) {
  if (/token=/.test(loc.hash) || /token=/.test(loc.search)) h.replaceState(null, '', loc.pathname)
}

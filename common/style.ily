% Estilo común a todas las partituras.
% Se incluye justo después de \version:
%   \include "../../../common/style.ily"

\pointAndClickOff   % sin enlaces al código fuente en el PDF

% Crédito bajo el compositor, algo más pequeño y con enlace al canal.
% En las obras originales no se usa: el nombre va en composer.
%   arranger = \transcribedBy   % pasa la obra a otro instrumento sin cambiar la música
%   arranger = \arrangedBy      % cambia la armonía, las voces o la forma
creditLine =
#(define-scheme-function (role) (string?)
  #{
    \markup \fontsize #-1 {
      #role
      \with-url #"https://www.youtube.com/@xavierjimenez" "Xavier Jiménez-Albán"
    }
  #})

transcribedBy = \creditLine "Transcribed by"
arrangedBy = \creditLine "Arranged by"

\layout {
  \context {
    \Staff
    \omit StringNumber   % oculta los círculos en el pentagrama
  }
}

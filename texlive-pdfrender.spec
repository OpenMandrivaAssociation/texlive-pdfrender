%global tl_name pdfrender
%global tl_revision 79461

Name:		texlive-%{tl_name}
Epoch:		1
Version:	1.8
Release:	%{tl_revision}.1
Summary:	Control rendering parameters
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/latex/contrib/pdfrender
License:	lppl1.3c
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/pdfrender.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/pdfrender.doc.r%{tl_revision}.tar.xz
Source2:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/pdfrender.source.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
The package provides interfaces for the user to control PDF parameters,
such as line width or text rendering mode. The control operations work
in a manner very similar to that of the color package.


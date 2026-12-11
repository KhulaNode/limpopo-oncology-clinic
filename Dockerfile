FROM python:3.13-alpine AS build

WORKDIR /site
COPY build.py ./
COPY assets/site.css assets/site.js assets/
COPY assets/site-photography/ assets/site-photography/
COPY assets/branding/real-photos/ assets/branding/real-photos/
COPY assets/branding/doctors/ assets/branding/doctors/
COPY assets/branding/website-highlights/ assets/branding/website-highlights/
RUN python build.py && chmod -R a+rX dist

FROM nginxinc/nginx-unprivileged:stable-alpine
COPY --from=build /site/dist/ /usr/share/nginx/html/
EXPOSE 8080

{{/*
Expand the name of the chart.
*/}}
{{- define "todo-chatbot-phase5.name" -}}
{{- default .Chart.Name .Values.nameOverride | trunc 63 | trimSuffix "-" }}
{{- end }}

{{/*
Create a default fully qualified app name.
We truncate at 63 chars because some Kubernetes name fields are limited to this (by the DNS naming spec).
If release name contains chart name it will be used as a full name.
*/}}
{{- define "todo-chatbot-phase5.fullname" -}}
{{- if .Values.fullnameOverride }}
{{- .Values.fullnameOverride | trunc 63 | trimSuffix "-" }}
{{- else }}
{{- $name := default .Chart.Name .Values.nameOverride }}
{{- if contains $name .Release.Name }}
{{- .Release.Name | trunc 63 | trimSuffix "-" }}
{{- else }}
{{- printf "%s-%s" .Release.Name $name | trunc 63 | trimSuffix "-" }}
{{- end }}
{{- end }}
{{- end }}

{{/*
Create chart name and version as used by the chart label.
*/}}
{{- define "todo-chatbot-phase5.chart" -}}
{{- printf "%s-%s" .Chart.Name .Chart.Version | replace "+" "_" | trunc 63 | trimSuffix "-" }}
{{- end }}

{{/*
Common labels
*/}}
{{- define "todo-chatbot-phase5.labels" -}}
helm.sh/chart: {{ include "todo-chatbot-phase5.chart" . }}
{{ include "todo-chatbot-phase5.selectorLabels" . }}
{{- if .Chart.AppVersion }}
app.kubernetes.io/version: {{ .Chart.AppVersion | quote }}
{{- end }}
app.kubernetes.io/managed-by: {{ .Release.Service }}
{{- end }}

{{/*
Backend-specific labels
*/}}
{{- define "todo-chatbot-phase5.backend.labels" -}}
{{- include "todo-chatbot-phase5.labels" . }}
app.kubernetes.io/name: {{ include "todo-chatbot-phase5.name" . }}-backend
app.kubernetes.io/instance: {{ .Release.Name }}-backend
{{- end }}

{{/*
Backend-specific selectors
*/}}
{{- define "todo-chatbot-phase5.backend.selectorLabels" -}}
app.kubernetes.io/name: {{ include "todo-chatbot-phase5.name" . }}-backend
app.kubernetes.io/instance: {{ .Release.Name }}-backend
{{- end }}

{{/*
Frontend-specific labels
*/}}
{{- define "todo-chatbot-phase5.frontend.labels" -}}
{{- include "todo-chatbot-phase5.labels" . }}
app.kubernetes.io/name: {{ include "todo-chatbot-phase5.name" . }}-frontend
app.kubernetes.io/instance: {{ .Release.Name }}-frontend
{{- end }}

{{/*
Frontend-specific selectors
*/}}
{{- define "todo-chatbot-phase5.frontend.selectorLabels" -}}
app.kubernetes.io/name: {{ include "todo-chatbot-phase5.name" . }}-frontend
app.kubernetes.io/instance: {{ .Release.Name }}-frontend
{{- end }}

{{/*
Notification-specific labels
*/}}
{{- define "todo-chatbot-phase5.notification.labels" -}}
{{- include "todo-chatbot-phase5.labels" . }}
app.kubernetes.io/name: {{ include "todo-chatbot-phase5.name" . }}-notification
app.kubernetes.io/instance: {{ .Release.Name }}-notification
{{- end }}

{{/*
Notification-specific selectors
*/}}
{{- define "todo-chatbot-phase5.notification.selectorLabels" -}}
app.kubernetes.io/name: {{ include "todo-chatbot-phase5.name" . }}-notification
app.kubernetes.io/instance: {{ .Release.Name }}-notification
{{- end }}

{{/*
Recurring Task-specific labels
*/}}
{{- define "todo-chatbot-phase5.recurringTask.labels" -}}
{{- include "todo-chatbot-phase5.labels" . }}
app.kubernetes.io/name: {{ include "todo-chatbot-phase5.name" . }}-recurring-task
app.kubernetes.io/instance: {{ .Release.Name }}-recurring-task
{{- end }}

{{/*
Recurring Task-specific selectors
*/}}
{{- define "todo-chatbot-phase5.recurringTask.selectorLabels" -}}
app.kubernetes.io/name: {{ include "todo-chatbot-phase5.name" . }}-recurring-task
app.kubernetes.io/instance: {{ .Release.Name }}-recurring-task
{{- end }}

{{/*
Create the name of the service account to use
*/}}
{{- define "todo-chatbot-phase5.serviceAccountName" -}}
{{- if .Values.serviceAccount.create }}
{{- default (include "todo-chatbot-phase5.fullname" .) .Values.serviceAccount.name }}
{{- else }}
{{- default "default" .Values.serviceAccount.name }}
{{- end }}
{{- end }}

{{/*
Create the name of the backend deployment
*/}}
{{- define "todo-chatbot-phase5.backend.fullname" -}}
{{- printf "%s-%s" (include "todo-chatbot-phase5.fullname" .) "backend" | trunc 63 | trimSuffix "-" }}
{{- end }}

{{/*
Create the name of the frontend deployment
*/}}
{{- define "todo-chatbot-phase5.frontend.fullname" -}}
{{- printf "%s-%s" (include "todo-chatbot-phase5.fullname" .) "frontend" | trunc 63 | trimSuffix "-" }}
{{- end }}

{{/*
Create the name of the notification deployment
*/}}
{{- define "todo-chatbot-phase5.notification.fullname" -}}
{{- printf "%s-%s" (include "todo-chatbot-phase5.fullname" .) "notification" | trunc 63 | trimSuffix "-" }}
{{- end }}

{{/*
Create the name of the recurring task deployment
*/}}
{{- define "todo-chatbot-phase5.recurringTask.fullname" -}}
{{- printf "%s-%s" (include "todo-chatbot-phase5.fullname" .) "recurring-task" | trunc 63 | trimSuffix "-" }}
{{- end }}
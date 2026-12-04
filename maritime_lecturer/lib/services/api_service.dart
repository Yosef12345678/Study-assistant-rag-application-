// lib/services/api_service.dart

import 'dart:convert';
import 'package:http/http.dart' as http;
import '../models/message.dart';

class ApiService {
  static const String baseUrl = 'http://localhost:8000';
  static const Duration timeout = Duration(seconds: 30);

  Future<ChatMessage> askLecturer(String subject, String question) async {
    final url = Uri.parse('$baseUrl/chat');

    try {
      final response = await http.post(
        url,
        headers: {'Content-Type': 'application/json'},
        body: jsonEncode({
          'subject': subject,
          'question': question,
        }),
      ).timeout(timeout);

      if (response.statusCode == 200) {
        final data = jsonDecode(response.body);
        final answer = data['answer'] ?? 'No answer received';
        final sources = data['sources'] as List<dynamic>? ?? [];
        final confidence = data['confidence'] as double?;

        final formattedSources = sources.map((s) {
          final source = s['source'] ?? 'Unknown';
          final page = s['page'] ?? 0;
          return '$source (p.$page)';
        }).toList();

        // Clean the answer: remove markdown formatting, asterisks, etc.
        String cleanAnswer = _sanitizeAnswer(answer);

        if (confidence != null) {
          cleanAnswer += '\n\nConfidence: ${(confidence * 100).toStringAsFixed(1)}%';
        }

        return ChatMessage.lecturer(cleanAnswer, sources: formattedSources);
      } else {
        return ChatMessage.lecturer(
          'Error: Server returned status ${response.statusCode}. Please try again.',
        );
      }
    } on http.ClientException catch (e) {
      return ChatMessage.lecturer(
        'Error: Cannot connect to the lecturer. Please ensure the backend is running on http://localhost:8000\nDetails: ${e.message}',
      );
    } on FormatException catch (_) {
      return ChatMessage.lecturer(
        'Error: Invalid response from server. Please try again.',
      );
    } catch (e) {
      return ChatMessage.lecturer(
        'Error: An unexpected error occurred. Please try again.\nDetails: $e',
      );
    }
  }

  /// Removes markdown formatting, asterisks, and other informal markup
  String _sanitizeAnswer(String text) {
    return text
        // Remove bold/italic markdown
        .replaceAll(RegExp(r'\*\*(.*?)\*\*'), r'$1')
        .replaceAll(RegExp(r'\*(.*?)\*'), r'$1')
        .replaceAll(RegExp(r'__(.*?)__'), r'$1')
        .replaceAll(RegExp(r'_(.*?)_'), r'$1')
        // Remove code blocks
        .replaceAll(RegExp(r'```[\s\S]*?```'), '')
        .replaceAll(RegExp(r'`([^`]+)`'), r'$1')
        // Remove headers
        .replaceAll(RegExp(r'^#{1,6}\s*', multiLine: true), '')
        // Remove bullet points markdown
        .replaceAll(RegExp(r'^[\s]*[-*+]\s+', multiLine: true), '• ')
        // Remove markdown numbered list markers but keep our structured numbering
        .replaceAll(RegExp(r'^[\s]*\d+\.\s+', multiLine: true), '')
        // Remove horizontal rules
        .replaceAll(RegExp(r'^[\s]*[-*_]{3,}[\s]*$', multiLine: true), '')
        // Remove blockquotes
        .replaceAll(RegExp(r'^[\s]*>\s*', multiLine: true), '')
        // Clean up multiple newlines
        .replaceAll(RegExp(r'\n{3,}'), '\n\n')
        // Trim
        .trim();
  }

  Future<List<String>> getSubjects() async {
    final url = Uri.parse('$baseUrl/subjects');

    try {
      final response = await http.get(url).timeout(timeout);

      if (response.statusCode == 200) {
        final data = jsonDecode(response.body);
        if (data is List) {
          return data.map((e) => e.toString()).toList();
        }
      }
      return ['Electrical', 'Automation', 'Electronics', 'Mechanical', 'Quize'];
    } catch (_) {
      return ['Electrical', 'Automation', 'Electronics', 'Mechanical', 'Quize'];
    }
  }
}
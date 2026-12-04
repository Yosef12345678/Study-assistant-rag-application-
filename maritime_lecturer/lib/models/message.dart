// lib/models/message.dart

class ChatMessage {
  final String role; // 'user' or 'lecturer'
  final String text;
  final List<String> sources;

  ChatMessage({
    required this.role,
    required this.text,
    this.sources = const [],
  });

  factory ChatMessage.user(String text) {
    return ChatMessage(role: 'user', text: text);
  }

  factory ChatMessage.lecturer(String text, {List<String> sources = const []}) {
    return ChatMessage(role: 'lecturer', text: text, sources: sources);
  }

  factory ChatMessage.loading() {
    return ChatMessage(role: 'lecturer', text: '', sources: const []);
  }

  bool get isUser => role == 'user';
  bool get isLecturer => role == 'lecturer';
  bool get isLoading => text.isEmpty && role == 'lecturer';
}
